"""Milestone 06: a small decoder-only transformer."""

import torch
import torch.nn as nn
import torch.nn.functional as F


class FeedForward(nn.Module):
    def __init__(self, n_embd, dropout):
        super().__init__()
        # TODO: Linear(n_embd -> 4*n_embd), nonlinearity, Linear back, dropout

    def forward(self, x):
        raise NotImplementedError


class Block(nn.Module):
    def __init__(self, n_embd, n_head, block_size, dropout):
        super().__init__()
        # TODO: LayerNorm -> MultiHeadAttention, LayerNorm -> FeedForward (from 05 / above)

    def forward(self, x):
        # TODO: x = x + attn(ln1(x)); x = x + ffwd(ln2(x))
        raise NotImplementedError


class GPT(nn.Module):
    def __init__(self, vocab_size, n_embd, n_head, n_layer, block_size, dropout):
        super().__init__()
        # TODO: token embedding, position embedding, blocks, final LayerNorm, lm_head

    def forward(self, idx, targets=None):
        # TODO: return logits and (if targets given) cross-entropy loss
        raise NotImplementedError

    @torch.no_grad()
    def generate(self, idx, max_new_tokens):
        # TODO: crop context to block_size, predict, sample, append, repeat
        raise NotImplementedError
