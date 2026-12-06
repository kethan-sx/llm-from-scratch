"""Milestone 01: a tiny scalar autograd engine. Plain Python only."""


class Value:
    """A single number that remembers how it was computed."""

    def __init__(self, data, _children=(), _op=""):
        # TODO: store data, a grad initialised to 0, the parent nodes, the op name,
        #       and a _backward function that does nothing by default.
        raise NotImplementedError

    # TODO: __add__, __radd__, __mul__, __rmul__, __neg__, __sub__, __rsub__
    # TODO: __pow__ (constant exponent only), __truediv__, __rtruediv__
    # TODO: tanh, exp, relu

    def backward(self):
        # TODO: topologically sort the graph, set this node's grad to 1,
        #       then call each node's _backward in reverse order.
        raise NotImplementedError

    def __repr__(self):
        return f"Value(data={self.data}, grad={self.grad})"
