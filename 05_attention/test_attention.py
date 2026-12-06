"""Milestone 05: shape and causality tests. Run: python test_attention.py"""

import torch

from attention import Head, MultiHeadAttention

if __name__ == "__main__":
    torch.manual_seed(0)
    B, T, C = 2, 8, 32
    # TODO: shape test for Head and MultiHeadAttention
    # TODO: causality test: change x[:, -1] and check outputs at positions < T-1 are unchanged
    pass
