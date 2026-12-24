from __future__ import annotations
import json, sys
from pathlib import Path
import torch
import gradio as gr

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from arch import DynamicCharTokenizer, ARCHModel, NUCLEUS6

torch.set_num_threads(2)
DEVICE = torch.device("cpu")
CK = torch.load(ROOT / "artifacts" / "arch_model.pt", map_location=DEVICE, weights_only=False)
TOKENIZER = DynamicCharTokenizer.load(ROOT / "artifacts" / "tokenizer.json")
META = CK["meta_table"]
MODEL = ARCHModel(
    TOKENIZER.vocab_size,
    d_model=CK["config"]["d_model"],
    context_window=CK["config"]["context_window"],
    pad_id=TOKENIZER.pad_id,
    space_id=TOKENIZER.space_id,
    meta_table=META,
    dtok_slots=16,
    ar_window=8,
).to(DEVICE)
MODEL.load_state_dict(CK["model"])
MODEL.eval()
GUARD = NUCLEUS6(ROOT / "logs" / "nucleus6_chat_audit.jsonl")

def _history_to_text(history):
    parts = []
    for turn in (history or [])[-6:]:
        if isinstance(turn, dict):
            role, content = turn.get("role", ""), turn.get("content", "")
            if isinstance(content, str) and role in ("user", "assistant"):
                parts.append(("User: " if role == "user" else "Assistant: ") + content)
        elif isinstance(turn, (list, tuple)) and len(turn) == 2:
            if turn[0]: parts.append("User: " + str(turn[0]))
            if turn[1]: parts.append("Assistant: " + str(turn[1]))
    return "\n".join(parts)

@torch.inference_mode()
def respond(message, history):
    try:
        message = GUARD.prepare(message)
        context = _history_to_text(history)
        prompt = ((context + "\n") if context else "") + "User: " + message + "\nAssistant:"
        ids = TOKENIZER.encode(prompt, add_bos=True, add_eos=False)
        ids = ids[-CK["config"]["context_window"]:]
        x = torch.tensor([ids], dtype=torch.long, device=DEVICE)
        generated = MODEL.generate(x, max_new_tokens=160, temperature=0.82,
                                   top_k=24, eos_id=TOKENIZER.eos_id, sample=True)
        new_ids = generated[0, len(ids):].tolist()
        decoded = TOKENIZER.decode(new_ids).strip()
        GUARD.verify(generated.float(), input_ok=True)
        if not decoded:
            decoded = "Aucun caractère exploitable n’a été généré."
        return decoded
    except Exception as exc:
        return f"Erreur du prototype ARCH : {type(exc).__name__}: {exc}"

demo = gr.ChatInterface(
    fn=respond,
    title="ARCH 1.0 / 2.0 — prototype de recherche",
    description=(
        "Prototype local CPU entraîné sur le corpus SondeOps fourni. "
        "La génération est expérimentale et peut être incohérente ; ce n’est pas "
        "un assistant généraliste. Les mécanismes DToken/dTokSpace, Super Attention, "
        "Attention-Revers, CCM/CRC et NUCLEUS-6 sont intégrés au pipeline."
    ),
    examples=[
        "Résume les principes de l’architecture ARCH.",
        "Explique le rôle de dTokSpace.",
        "What is Attention-Revers?",
    ],
    save_history=True,
)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, inbrowser=True)
