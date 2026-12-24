
import sys
from pathlib import Path
import torch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from arch import DynamicCharTokenizer, ARCHModel, NUCLEUS6
from arch.dtokspace import DynamicTokenBuilder, DynamicTokenSpace
from arch.cordes import AttentionReverse, ContextualCordes, SuperAttention

def make_meta(tok):
    table = torch.zeros(tok.vocab_size, 6)
    for i, ch in enumerate(tok.itos):
        if i < 4: continue
        table[i] = torch.tensor([
            ord(ch) / 0x10FFFF,
            float(ch.isalpha()), float(ch.isdigit()), float(ch.isspace()),
            float(ch.isupper()), float(not (ch.isalnum() or ch.isspace()))
        ])
    return table

def test_tokenizer_round_trip():
    tok = DynamicCharTokenizer.from_texts(["Arch élan 123", "corde!"])
    s = "Arch élan 123"
    assert tok.decode(tok.encode(s)) == s

def test_dtoken_is_causal():
    tok = DynamicCharTokenizer.from_texts(["abcdefXYZ"])
    b = DynamicTokenBuilder(tok.vocab_size, 32, tok.pad_id, tok.space_id, make_meta(tok), 8)
    a = torch.tensor([tok.encode("abcdef")])
    b_ids = torch.tensor([tok.encode("abcXYZ")])
    with torch.no_grad():
        la, lb = b(a), b(b_ids)
    assert torch.allclose(la[:, :4], lb[:, :4], atol=1e-6)

def test_dtokspace_shapes_and_finite_loss():
    layer = DynamicTokenSpace(5, 32, slots=8, top_k=2)
    x = torch.randn(2, 16, 5, 32)
    y, loss, idx = layer(x)
    assert y.shape == x.shape and idx.shape == (2,16,5,2)
    assert torch.isfinite(loss)

def test_attention_reverse_is_causal():
    layer = AttentionReverse(32, window=6).eval()
    x = torch.randn(2, 12, 32)
    y1, *_ = layer(x)
    x2 = x.clone()
    x2[:, 8:] += 100
    y2, *_ = layer(x2)
    assert torch.allclose(y1[:, :8], y2[:, :8], atol=1e-5)

def test_super_attention_is_causal():
    layer = SuperAttention(32, n_levels=4, n_heads=4, max_context=16).eval()
    x = torch.randn(2, 12, 5, 32)
    w = torch.softmax(torch.randn(2,12,5), dim=-1)
    y1 = layer(x, w)
    x2 = x.clone()
    x2[:, 8:] += 100
    y2 = layer(x2, w)
    assert torch.allclose(y1[:, :8], y2[:, :8], atol=1e-5)

def test_contextual_cordes_finite_and_recurrence():
    layer = ContextualCordes(32, n_cords=5)
    x = torch.randn(2, 12, 5, 32)
    signal = torch.randn(2, 12, 32)
    y, crc, conf, aux = layer(x, signal)
    assert y.shape == signal.shape and crc.shape == signal.shape
    assert torch.isfinite(y).all() and torch.isfinite(aux["resonance"])
    assert aux["resonance"].item() < 1e-8

def test_full_model_forward_and_backward():
    tok = DynamicCharTokenizer.from_texts(["hello ARCH é", "corde world"])
    model = ARCHModel(tok.vocab_size, d_model=32, context_window=16,
                      pad_id=tok.pad_id, space_id=tok.space_id, meta_table=make_meta(tok),
                      dtok_slots=8, ar_window=4)
    a, b = tok.encode("hello ARCH"), tok.encode("corde world")
    n = min(len(a), len(b))
    ids = torch.tensor([a[:n], b[:n]])
    logits, aux = model(ids, phase=2)
    assert logits.shape == (2, ids.shape[1], tok.vocab_size)
    loss = logits.float().mean() + aux["dtok"] + aux["mps"] + aux["stability"] + aux["resonance"]
    loss.backward()
    assert torch.isfinite(logits).all()

def test_nucleus_audit_guard(tmp_path):
    n = NUCLEUS6(tmp_path / "audit.jsonl")
    assert n.prepare("bonjour\r\nARCH") == "bonjour\nARCH"
    try:
        n.prepare("bad\x00")
        assert False
    except ValueError:
        pass
    assert (tmp_path / "audit.jsonl").exists()
