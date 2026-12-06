# 01 · Backprop: a tiny autograd engine

## Goal
Write a scalar "Value" class that remembers how it was computed and can run backpropagation
through that graph to get the gradient of the output with respect to every input.
Plain Python only: no PyTorch, no NumPy.

## Prerequisites
- Derivatives of `+`, `*`, `**`, `exp`, `tanh` (you know these from calculus).
- The chain rule: if `L` depends on `y` and `y` depends on `x`, then `dL/dx = dL/dy * dy/dx`.
- Why gradients add up when one value is used in two places (multivariable chain rule).
- Topological sort of a graph (a short read is enough).

## What to build
- `engine.py`: a `Value` class with `data`, `grad`, its parents, and a `_backward` function.
  Support `+`, `-`, `*`, `/`, `**` (by a constant), `tanh`, `exp`, `relu`, and a `backward()` method.
- `test_engine.py`: check your gradients against numerical estimates
  `(f(x + h) - f(x - h)) / (2h)`.

## Done when
- [ ] `backward()` gives correct gradients for an expression with at least 5 operations
- [ ] A value used twice (like `a * a`) gets the right gradient (they accumulate)
- [ ] Every operation passes a numerical gradient check within `1e-5`
- [ ] You can explain on paper, without code, how `tanh`'s backward step is derived
