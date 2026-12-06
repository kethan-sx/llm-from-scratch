"""Milestone 02: neural net building blocks on top of your Value engine."""

import random
import sys

sys.path.append("../01_backprop")
from engine import Value  # noqa: E402


class Neuron:
    def __init__(self, n_inputs):
        # TODO: random weights (one per input) and a bias, all as Value
        raise NotImplementedError

    def __call__(self, x):
        # TODO: w · x + b, then a nonlinearity
        raise NotImplementedError

    def parameters(self):
        # TODO
        raise NotImplementedError


class Layer:
    def __init__(self, n_inputs, n_outputs):
        # TODO: a list of Neurons
        raise NotImplementedError

    def __call__(self, x):
        raise NotImplementedError

    def parameters(self):
        raise NotImplementedError


class MLP:
    def __init__(self, n_inputs, layer_sizes):
        # TODO: stack Layers, e.g. MLP(3, [4, 4, 1])
        raise NotImplementedError

    def __call__(self, x):
        raise NotImplementedError

    def parameters(self):
        raise NotImplementedError
