# 02 · MLP trained with your own engine

## Goal
Use the `Value` engine from 01 to build and train a small multi-layer perceptron
on a toy dataset. Still no PyTorch.

## Prerequisites
- Milestone 01 done.
- A neuron: weighted sum `w · x + b`, then a nonlinearity. (Dot product: brush up here.)
- A layer is many neurons side by side; an MLP is layers stacked.
- Loss functions: mean squared error. Gradient descent: `p -= lr * p.grad`.
- Why you must reset grads to zero every step.

## What to build
- `nn.py`: `Neuron`, `Layer`, `MLP` classes built on `Value`, each with a `parameters()` method.
- `train.py`: a training loop on a tiny dataset (for example, 4 inputs to ±1 targets,
  or a 2D "two moons" set you generate yourself): forward pass, loss, zero grads,
  backward, update.

## Done when
- [ ] Loss goes down steadily and ends near zero on the toy dataset
- [ ] You print or plot the loss every N steps
- [ ] Forgetting to zero grads breaks training, and you can explain why
- [ ] You can say how many parameters your MLP has and check it against `len(model.parameters())`
