"""Test Statement A for every rank set T, by two exact routes.

Route 1 (every sequence). List all (k + 1)! sequences c, tally x^nz(c) by
descent set, and compare with beta(T) computed from its alternating sum
over subsets, for every T in [1, k].

Route 2 (transfer). Build the same tally position by position, without
listing the sequences, and test that summing it over the subsets of each S
gives alpha(S). All terms of that sum are nonnegative and at most (k + 1)!,
so 64-bit integers hold them exactly; subset summation is invertible, so
this equality for every S is the same statement as Route 1's.

Run: python -B statement_a.py > statement_a.out
"""
# Standard Library
import argparse
import math
import time

# Third Party
import numpy as np

# First Party
from subword import alpha, beta


def init_parser():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('-b', '--brute', type=int, default=10,
                        help='largest k for route 1 (default 10)')
    parser.add_argument('-t', '--transfer', type=int, default=17,
                        help='largest k for route 2 (default 17)')
    parser.add_argument('-c', '--chunk', type=int, default=1 << 21,
                        help='sequences per batch in route 1')
    parser.add_argument('-p', '--plant', type=int, default=6,
                        help='largest k for the planted broken rule')
    return parser


def digits(start, stop, k):
    """Sequences number start to stop - 1, one row each, in mixed radix."""
    index = np.arange(start, stop, dtype=np.int64)
    out = np.zeros((k + 1, index.size), dtype=np.int8)
    for i in range(k):
        out[i] = index % (i + 2)
        index //= i + 2
    return out


def tally_batch(c, k, strict=False):
    masks = np.zeros(c.shape[1], dtype=np.int64)
    for i in range(k):
        above = c[i] > c[i + 1] if strict else c[i] >= c[i + 1]
        hit = (c[i] != 0) & above
        masks |= hit.astype(np.int64) << i
    nz = (c[:k] != 0).sum(axis=0)
    keys = masks * (k + 1) + nz
    return np.bincount(keys, minlength=(k + 1) << k)


def tally_all(k, chunk, strict=False):
    total = math.factorial(k + 1)
    out = np.zeros((k + 1) << k, dtype=np.int64)
    for start in range(0, total, chunk):
        batch = digits(start, min(start + chunk, total), k)
        out += tally_batch(batch, k, strict)
    return out.reshape(1 << k, k + 1)


def ranks_of(mask):
    return tuple(i + 1 for i in range(mask.bit_length()) if mask >> i & 1)


def check_brute(k, chunk, strict=False):
    table = tally_all(k, chunk, strict)
    bad = negative = 0
    for mask in range(1, 1 << k):
        poly = beta(ranks_of(mask))
        poly += [0] * (k + 1 - len(poly))
        negative += min(poly) < 0
        bad += poly != table[mask].tolist()
    return int(table.sum()), (1 << k) - 1, bad, negative


def transfer(k, strict=False):
    """The tally by descent set and nz, position by position.

    strict replaces the rule c_i >= c_(i+1) by c_i > c_(i+1): the planted
    error that the comparison must catch.
    """
    state = np.zeros((1, 2, 2), dtype=np.int64)
    state[0, 0, 0] = state[0, 1, 1] = 1
    for i in range(1, k):
        grown = np.zeros((2 << (i - 1), i + 2, i + 2), dtype=np.int64)
        half = 1 << (i - 1)
        for w in range(i + 2):
            step = 1 if w else 0
            # below start (u < w, or u = 0): position i is not a descent
            start = max(w + 1 if strict else w, 1)
            stay = state[:, :start].sum(axis=1)
            grown[:half, w, step:step + i + 1] += stay
            # from start up (u >= w and u != 0): position i is a descent
            if start <= i:
                fall = state[:, start:].sum(axis=1)
                grown[half:, w, step:step + i + 1] += fall
        state = grown
    out = np.zeros((1 << k, k + 1), dtype=np.int64)
    half = 1 << (k - 1)
    out[:half] = state[:, 0]
    out[half:] = state[:, 1:].sum(axis=1)
    return out


def alpha_table(k):
    out = np.zeros((1 << k, k + 1), dtype=np.int64)
    for mask in range(1 << k):
        poly = alpha(ranks_of(mask))
        out[mask, :len(poly)] = poly
    return out


def subset_sum(table, k):
    out = table.copy()
    for i in range(k):
        bit = 1 << i
        for start in range(bit, 1 << k, 2 * bit):
            out[start:start + bit] += out[start - bit:start]
    return out


def check_transfer(k, strict=False):
    table = transfer(k, strict)
    same = np.array_equal(subset_sum(table, k), alpha_table(k))
    return int(table.sum()), (1 << k) - 1, int((table < 0).sum()), same


def main(args):
    print('Route 1: every sequence, against the alternating sum')
    print('k  sequences  rank sets  mismatches  negative  seconds')
    for k in range(1, args.brute + 1):
        begin = time.time()
        count, sets, bad, negative = check_brute(k, args.chunk)
        assert count == math.factorial(k + 1)
        print('%d  %d  %d  %d  %d  %.1f' %
              (k, count, sets, bad, negative, time.time() - begin),
              flush=True)
    print('Route 2: transfer tally, summed over subsets, against alpha(S)')
    print('k  total  rank sets  negative entries  all equal  seconds')
    for k in range(1, args.transfer + 1):
        begin = time.time()
        count, sets, negative, same = check_transfer(k)
        assert count == math.factorial(k + 1)
        print('%d  %d  %d  %d  %s  %.1f' %
              (k, count, sets, negative, same, time.time() - begin),
              flush=True)
    print('Planted error: the rule c_i > c_(i+1) in place of >=')
    print('k  route 1 rank sets differing  route 2 all equal')
    for k in range(2, args.plant + 1):
        print('%d  %d  %s' % (k, check_brute(k, args.chunk, True)[2],
                              check_transfer(k, True)[3]))


if __name__ == '__main__':
    main(init_parser().parse_args())
