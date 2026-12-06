# 07 · Rotary position embeddings (RoPE)

> Start this only after 06_gpt trains and you have saved a baseline run.

## Goal
Replace the learned position embedding in your GPT with RoPE, which encodes position by rotating
query and key vectors. Compare against your 06 baseline.

## Prerequisites
- Milestone 06 done, with a saved baseline.
- 2D rotation matrices: rotating a vector `(x, y)` by angle θ.
- Complex numbers as rotations (optional, but makes RoPE click): multiplying by `e^{iθ}`.
- Why a dot product of two rotated vectors depends only on the difference of their angles
  (this is the whole reason RoPE encodes *relative* position).

## What to build
- `rope.py`: precompute the cos/sin tables for each position and frequency, and
  `apply_rope(x, cos, sin)` that rotates pairs of dimensions.
- Use it inside your attention head on `q` and `k` (not `v`), and remove the learned position embedding.
- `test_rope.py`: check that `q·k` after RoPE depends only on relative position.

## Done when
- [ ] Relative-position test passes (shift both positions by the same amount, score stays the same)
- [ ] GPT with RoPE trains with the same config as the 06 baseline
- [ ] You log the val loss for both in `08_ablations/results_log.md`
- [ ] You can explain on paper why RoPE is applied to q and k but not v
