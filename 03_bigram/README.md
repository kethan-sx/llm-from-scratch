# 03 · Bigram language model (first PyTorch milestone)

## Goal
Build the simplest possible language model: predict the next character from only the current
character. Do it twice: once by counting, once as a tiny neural net trained with PyTorch.

## Prerequisites
- Milestones 01 and 02 done. You now get to use `loss.backward()` because you have built it yourself.
- PyTorch tensors: shape, indexing, `torch.zeros`, broadcasting, `@` for matrix multiply.
- One-hot vectors, softmax, sampling from a probability distribution.
- Negative log-likelihood (cross-entropy) as a loss.

## What to build
- `bigram.py`:
  1. Load a text file (a names list or a small text works), build a char-to-index vocabulary.
  2. **Counting version:** a `V x V` table of bigram counts, turned into probabilities. Sample from it.
  3. **Neural version:** an embedding table (`V x V` weights) trained with cross-entropy.
     Compare its loss to the counting version.

## Done when
- [ ] Counting model samples text that looks roughly like the training data
- [ ] You report the average negative log-likelihood of the counting model
- [ ] Neural model reaches about the same loss as the counting model, and you can explain why
- [ ] You can explain what one row of the weight matrix means
