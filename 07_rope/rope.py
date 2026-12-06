"""Milestone 07: rotary position embeddings."""

import torch


def precompute_rope(head_size, block_size, base=10000.0):
    # TODO: frequencies for each pair of dimensions, angles = positions x frequencies,
    #       return cos and sin tables of shape (block_size, head_size // 2)
    raise NotImplementedError


def apply_rope(x, cos, sin):
    # x: (B, T, head_size)
    # TODO: split x into pairs, rotate each pair by its angle, put back together
    raise NotImplementedError
