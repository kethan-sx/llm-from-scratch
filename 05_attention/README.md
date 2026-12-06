# 05 · Self-attention: one head, then multi-head

## Goal
Implement scaled dot-product self-attention with a causal mask, first as a single head,
then as multi-head attention. Test it with shapes you check by hand.

## Prerequisites (linear algebra matters most here)
- Matrix multiplication and tracking shapes: `(B, T, C) @ (C, H) -> (B, T, H)`.
- Transpose, and why `Q @ K^T` gives a `(T, T)` table of similarity scores.
- Softmax along a dimension, and why we divide by `sqrt(head_size)`.
- Causal masking: a token may only look at itself and earlier tokens.
- `nn.Module`, `nn.Linear`, `register_buffer` in PyTorch.

## What to build
- `attention.py`:
  1. `Head`: query, key, value projections, causal mask, softmax, weighted sum of values.
  2. `MultiHeadAttention`: several `Head`s in parallel, concatenated, then an output projection.
- `test_attention.py`: shape checks and a check that the mask blocks the future.

## Done when
- [ ] You can write the shape of every tensor in `Head.forward` on paper before running it
- [ ] Output shapes are correct for `(B, T, C)` inputs
- [ ] Changing a future token does not change earlier outputs (causal mask test)
- [ ] Each row of the attention weights sums to 1
- [ ] Multi-head output has the same shape as the input
