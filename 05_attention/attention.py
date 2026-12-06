"""Milestone 05: single-head and multi-head causal self-attention."""

import torch
import torch.nn as nn
import torch.nn.functional as F


class Head(nn.Module):
    def __init__(self, n_embd, head_size, block_size):
        super().__init__()
        # TODO: key, query, value linear layers (no bias)
        # TODO: register a lower-triangular mask buffer of size block_size x block_size

    def forward(self, x):
        # x: (B, T, C)
        # TODO: compute q, k, v
        # TODO: scores = q @ k^T / sqrt(head_size)       -> (B, T, T)
        # TODO: mask future positions with -inf, softmax over the last dim
        # TODO: return weights @ v                       -> (B, T, head_size)
        raise NotImplementedError


class MultiHeadAttention(nn.Module):
    def __init__(self, n_embd, n_head, block_size):
        super().__init__()
        # TODO: n_head Heads with head_size = n_embd // n_head, plus an output projection

    def forward(self, x):
        # TODO: run every head, concatenate on the last dim, project
        raise NotImplementedError
