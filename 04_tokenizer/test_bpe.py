"""Milestone 04: round-trip tests. Run: python test_bpe.py"""

from bpe import BPETokenizer

SAMPLES = [
    "hello world",
    "the quick brown fox jumps over the lazy dog",
    "emoji 🚀🔥",
    "नमस्ते दुनिया",
]

if __name__ == "__main__":
    # TODO: train a tokenizer, then assert decode(encode(s)) == s for every sample
    # TODO: print the compression ratio
    pass
