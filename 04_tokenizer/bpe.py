"""Milestone 04: Byte Pair Encoding tokenizer."""


def get_pair_counts(ids):
    # TODO: count how often each adjacent pair (a, b) appears in a list of ints
    raise NotImplementedError


def merge(ids, pair, new_id):
    # TODO: replace every occurrence of pair in ids with new_id
    raise NotImplementedError


class BPETokenizer:
    def __init__(self):
        self.merges = {}  # (int, int) -> int
        self.vocab = {}   # int -> bytes

    def train(self, text, vocab_size):
        # TODO: start from the UTF-8 bytes of text (ids 0..255),
        #       merge the most common pair until vocab_size is reached
        raise NotImplementedError

    def encode(self, text):
        # TODO: bytes -> apply learned merges in the order they were learned
        raise NotImplementedError

    def decode(self, ids):
        # TODO: ids -> bytes -> str (think about invalid UTF-8)
        raise NotImplementedError
