# 04 · BPE tokenizer from scratch

## Goal
Write a Byte Pair Encoding tokenizer: start from raw bytes, repeatedly merge the most common
adjacent pair into a new token, and be able to encode and decode text with the merges you learned.

## Prerequisites
- UTF-8: text is bytes, and one character can be several bytes.
- Python dicts and counting pairs.
- Why models use subword tokens instead of characters or whole words (vocab size vs sequence length).

## What to build
- `bpe.py`: a `BPETokenizer` with `train(text, vocab_size)`, `encode(text)`, and `decode(ids)`.
- `test_bpe.py`: round-trip tests.

## Done when
- [ ] `decode(encode(s)) == s` for English, emoji, and non-English text
- [ ] Training on a few MB of text gives a vocab of a size you choose (e.g. 512)
- [ ] You report the compression ratio (bytes in / tokens out) on held-out text
- [ ] You can print the first 20 merges and explain what they learned
