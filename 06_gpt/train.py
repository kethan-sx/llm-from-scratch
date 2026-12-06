"""Milestone 06: train the GPT and sample from it."""

import torch

import config
from model import GPT

# TODO: torch.manual_seed(config.seed)
# TODO: load ../data/<dataset>.txt, build vocab, encode to a tensor
# TODO: 90/10 train/val split
# TODO: get_batch(split) -> (x, y) of shape (batch_size, block_size)
# TODO: estimate_loss() averaging over eval_iters batches, with model.eval()/model.train()
# TODO: model, AdamW optimizer, training loop, log train/val loss every eval_interval
# TODO: save checkpoint and loss history; print a generated sample
