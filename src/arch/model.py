from __future__ import annotations
import torch
from torch import nn
import torch.nn.functional as F
from .dtokspace import DynamicTokenBuilder, DynamicTokenSpace
from .cordes import HLCTC_S, DperD, AttentionReverse, ContextualCordes, MPS_ADN, SuperAttention

class ARCHModel(nn.Module):
    """Executable ARCH research prototype (character-level, causal, CordeDLia)."""
    def __init__(self, vocab_size: int, d_model: int = 96, context_window: int = 96,
                 pad_id: int = 0, space_id: int = 4, meta_table: torch.Tensor | None = None,
                 dtok_slots: int = 32, ar_window: int = 12):
        super().__init__()
        if meta_table is None:
            meta_table = torch.zeros(vocab_size, 6)
        self.vocab_size, self.d_model = vocab_size, d_model
        self.context_window = context_window
        self.token_builder = DynamicTokenBuilder(
            vocab_size, d_model, pad_id, space_id, meta_table, context_window
        )
        self.dtokspace = DynamicTokenSpace(5, d_model, slots=dtok_slots, top_k=3)
        self.hltc_s = HLCTC_S(d_model, 5, top_levels=4)
        self.dperd = DperD(d_model, n_blocks=4, active_blocks=2)
        self.super_attention = SuperAttention(d_model, n_levels=4, n_heads=4, max_context=context_window)
        self.attention_reverse = AttentionReverse(d_model, window=ar_window)
        self.ccm = ContextualCordes(d_model, n_cords=5)
        self.mps_adn = MPS_ADN(d_model)
        self.hme_refine = nn.Sequential(nn.Linear(d_model * 2, d_model),
                                        nn.GELU(), nn.Linear(d_model, d_model))
        self.norm = nn.LayerNorm(d_model)
        self.decoder = nn.Linear(d_model, vocab_size, bias=False)
        self.dropout = nn.Dropout(0.08)

    def forward(self, input_ids: torch.Tensor, phase: int = 2):
        levels = self.token_builder(input_ids)
        aligned, dtok_loss, active_codes = self.dtokspace(levels, phase=phase)
        level_weights, active_levels = self.hltc_s(aligned, phase=phase)
        fused = (aligned * level_weights.unsqueeze(-1)).sum(dim=2)
        # Arch 1.0: hierarchical causal Q/K/V at char/st/emb/HME scales.
        super_ctx = self.super_attention(aligned, level_weights)
        dperd, sparse_loss, block_weights = self.dperd(fused)
        ar_context, force_weights, cord_fields = self.attention_reverse(dperd + 0.15 * super_ctx)
        ccm_levels = aligned * active_levels.unsqueeze(-1).to(aligned.dtype)
        ccm, crc, confidence, cord_aux = self.ccm(ccm_levels, ar_context)
        hot, mps_loss = self.mps_adn(ccm)
        if phase == 1:
            hme = 0.5 * (aligned[:, :, 0] + aligned[:, :, 1])
        else:
            hme = 0.5 * (aligned[:, :, 3] + aligned[:, :, 4])
        refined = self.hme_refine(torch.cat([hot, hme], dim=-1))
        hidden = self.norm(self.dropout(dperd + 0.15 * super_ctx + ccm + 0.15 * ar_context + 0.1 * refined + 0.05 * crc))
        logits = self.decoder(hidden)
        aux = {
            "dtok": dtok_loss,
            "mps": mps_loss,
            "sparse": sparse_loss,
            "stability": cord_aux["stability"],
            "resonance": cord_aux["resonance"],
            "confidence": confidence.mean(),
            "energy": cord_aux["energy"],
            "active_levels": active_levels.float().mean(),
            "active_codes": active_codes.detach(),
            "block_weights": block_weights.detach(),
            "force_weights": force_weights.detach(),
            "super_context": super_ctx.detach(),
        }
        return logits, aux

    @torch.no_grad()
    def generate(self, input_ids: torch.Tensor, max_new_tokens: int = 160,
                 temperature: float = 0.85, top_k: int = 20, eos_id: int = 3,
                 sample: bool = True):
        self.eval()
        ids = input_ids
        finished = torch.zeros(ids.shape[0], dtype=torch.bool, device=ids.device)
        for _ in range(max_new_tokens):
            ctx = ids[:, -self.context_window:]
            logits, _ = self(ctx, phase=2)
            next_logits = logits[:, -1, :] / max(temperature, 1e-4)
            if top_k and top_k < next_logits.shape[-1]:
                vals, inds = next_logits.topk(top_k, dim=-1)
                filt = torch.full_like(next_logits, -1e9)
                filt.scatter_(1, inds, vals)
                next_logits = filt
            if sample:
                probs = F.softmax(next_logits, dim=-1)
                nxt = torch.multinomial(probs, 1).squeeze(1)
            else:
                nxt = next_logits.argmax(dim=-1)
            nxt = torch.where(finished, torch.full_like(nxt, eos_id), nxt)
            ids = torch.cat([ids, nxt[:, None]], dim=1)
            finished |= nxt.eq(eos_id)
            if finished.all():
                break
        return ids
