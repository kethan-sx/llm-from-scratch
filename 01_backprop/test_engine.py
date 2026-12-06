"""Milestone 01: check your gradients against numerical estimates. Run: python test_engine.py"""

from engine import Value


def numerical_grad(f, x, h=1e-6):
    # TODO: central difference estimate of df/dx at x
    raise NotImplementedError


def test_add_mul():
    # TODO: build a small expression, call backward(), compare each grad with numerical_grad
    pass


def test_reuse_accumulates():
    # TODO: a = Value(3.0); b = a * a; check a.grad == 6 after b.backward()
    pass


def test_tanh_exp_relu():
    # TODO
    pass


if __name__ == "__main__":
    test_add_mul()
    test_reuse_accumulates()
    test_tanh_exp_relu()
    print("all tests ran (make sure they actually assert something!)")
