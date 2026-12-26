"""Test Statement C's arithmetic, and compare constants with the records.

For every nonempty T in [1, K] and every n from 2 to N, this tests that
each a_d(T) is a nonnegative integer and that the character of H(T) +
(-1)^|T| V equals the permutation character at every number of fixed
letters. It also reprints the table of beta(T), a row of g(k, d) and the
a_d samples of an earlier check of the paper, and the points of that
check that can be computed.

Run: python -B statement_c.py > statement_c.out
"""
# Standard Library
import argparse
from itertools import combinations

# First Party
from subword import a_coefficients, beta, falling, g_table, peval, pshow

TABLE = {(1, ): 'x', (2, ): '2x + x^2', (1, 3): '3x^2 + 2x^3',
         (2, 4): '8x^2 + 12x^3 + 5x^4',
         (1, 3, 5): '15x^3 + 30x^4 + 16x^5',
         (2, 4, 6): '48x^3 + 152x^4 + 166x^5 + 61x^6',
         (1, 3, 5, 7): '105x^4 + 420x^5 + 588x^6 + 272x^7'}
SAMPLES = {(1, 3): [3, 2], (2, 4): [13, 22, 5], (1, 3, 5): [30, 155, 110, 16]}
G_ROW_6 = [1, -1, 1, 10, 20, 9, 1]


def init_parser():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('-k', '--max-rank', type=int, default=10,
                        help='rank sets inside [1, k] (default 10)')
    parser.add_argument('-n', '--letters', type=int, default=9,
                        help='largest alphabet size (default 9)')
    return parser


def all_sets(top):
    for size in range(1, top + 1):
        yield from combinations(range(1, top + 1), size)


def check_module(ranks, letters):
    """(a negative a_d exists, count of (n, f) where characters differ)."""
    poly = beta(ranks)
    sign = (-1)**len(ranks)
    coefficients = a_coefficients(ranks)
    negative = any(a < 0 for a in coefficients.values())
    bad = 0
    for n in range(2, letters + 1):
        for f in range(n + 1):
            left = peval(poly, f - 1) + sign * (f - 1)
            right = sum(a * falling(f, d) for d, a in coefficients.items()
                        if d <= n)
            bad += left != right
    return negative, bad


def main(args):
    sets = list(all_sets(args.max_rank))
    results = [check_module(r, args.letters) for r in sets]
    print('Statement C: %d rank sets in [1, %d], n = 2 to %d: a negative '
          'a_d in %d sets; character mismatches %d' %
          (len(sets), args.max_rank, args.letters,
           sum(r[0] for r in results), sum(r[1] for r in results)))
    print('Table of beta(T) as the records print it:')
    for ranks, text in TABLE.items():
        print('  T = %s: %s; equal to the record: %s' %
              (ranks, pshow(beta(ranks)), pshow(beta(ranks)) == text))
    table = g_table(14)
    row = [table[6, d] for d in range(7)]
    print('g(6, d), d = 0..6: %s; equal to the record: %s' %
          (row, row == G_ROW_6))
    for ranks, values in SAMPLES.items():
        found = a_coefficients(ranks)
        got = [found[d] for d in sorted(found)]
        print('a_d(%s), d = 2..: %s; equal to the record: %s' %
              (ranks, got, got == values))
    two = {k: table.get((k, 2), 0) for k in range(15)}
    print('Verdict point 1: g(1, 2) = %d, while (-1)^1 + g(0, 2) = %d; '
          'the display fails at k = 1' % (two[1], -1 + two[0]))
    print('  it holds for k = 2 to 14: %s' % all(
        two[k] == (-1)**k + two[k - 1] for k in range(2, 15)))
    print('  closed form (1 + (-1)^k)/2 for k = 1 to 14: %s' % all(
        two[k] == (1 + (-1)**k) // 2 for k in range(1, 15)))
    negative = sum(1 for r in sets if beta(r)[1:2] and
                   beta(r)[1] + (-1)**len(r) < 0)
    print('Verdict point 2: rank sets in [1, %d] with c_1 = b_1 + (-1)^|T| '
          'negative: %d of %d' % (args.max_rank, negative, len(sets)))
    empty = [k for k in range(1, 10)
             if peval(beta(tuple(range(1, k + 1))), 1) + (-1)**k == 0]
    print('Verdict point 6: at n = 2, H + (-1)^|T| V has dimension 0 for T = '
          '[1, k] at k in %s (k from 1 to 9)' % empty)
    print('  for T = {1}: a_d = %s, so the module is the empty one' %
          a_coefficients((1, )))


if __name__ == '__main__':
    main(init_parser().parse_args())
