"""Milestone 03: bigram language model, counting version and neural version."""

import torch

# TODO: load text from a file in ../data/ (not committed; see .gitignore)
# TODO: build vocabulary: stoi (char -> int), itos (int -> char)

# ---- Counting version ----
# TODO: count bigrams into a V x V tensor
# TODO: normalise rows into probabilities (add smoothing so nothing is zero)
# TODO: sample some text with torch.multinomial
# TODO: compute average negative log-likelihood over the data

# ---- Neural version ----
# TODO: build (x, y) pairs of consecutive characters
# TODO: W = torch.randn(V, V, requires_grad=True)
# TODO: training loop: logits -> cross-entropy -> backward -> update
# TODO: compare final loss with the counting version
