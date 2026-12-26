"""Compute the true homology of the order complex, in every dimension.

For each case this lists the chains of selected words, builds every
boundary map, and finds its rank over the rationals. Reduced homology in
each dimension is then an exact count. On the top cycles it computes the
trace of each permutation of the letters, and compares it with beta(T)(f -
1), with the sum over the sequences c of (f - 1)^nz(c), and with the
permutation character of Statement C.

Run: python -B homology_check.py > homology_check.out
"""
# Standard Library
import argparse
import time

# First Party
from subword import (a_coefficients, beta, falling, fixed, group, homology,
                     nonzero, peval, spell, trace_on_cycles, with_descents)

CASES = ('2:1,2', '2:1,3', '3:1,2', '2:2,3', '2:2,4', '2:1,2,3', '2:1,3,4',
         '2:1,2,4', '3:1,3', '3:2,3', '3:1,2,3', '4:1,2', '4:1,3',
         # the five rank sets with largest member 5 that the source's
         # three families do not reach (families.out), then one at n = 3
         '2:1,2,5', '2:1,3,5', '2:1,4,5', '2:2,3,5', '2:2,4,5', '3:1,3,5')


def init_parser():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('-c', '--cases', default=';'.join(CASES),
                        help='semicolon-separated n:t1,t2,... cases')
    return parser


def parse(case):
    n, ranks = case.split(':')
    return int(n), tuple(int(r) for r in ranks.split(','))


def check_traces(n, ranks, cells, kernel):
    """Count the permutations at which any of the three characters differ."""
    poly = beta(ranks)
    found = with_descents(ranks)
    sign = (-1)**len(ranks)
    coefficients = a_coefficients(ranks)
    bad = 0
    values = {}
    for g in group(n):
        f = fixed(g)
        trace = trace_on_cycles(g, cells, kernel)
        by_poly = peval(poly, f - 1)
        by_sum = sum((f - 1)**nonzero(c) for c in found)
        module = sum(a * falling(f, d) for d, a in coefficients.items()
                     if d <= n)
        bad += not (trace == by_poly == by_sum
                    and trace + sign * (f - 1) == module)
        values[f] = int(trace)
    return bad, values


def run_case(n, ranks):
    begin = time.time()
    bettis, top, cells, kernel = homology(n, ranks)
    bad, values = check_traces(n, ranks, cells, kernel)
    nonzero_dims = {d: b for d, b in bettis.items() if b}
    expected = peval(beta(ranks), n - 1)
    only_top = set(nonzero_dims) == {len(ranks) - 1}
    print('n = %d  T = {%s}: reduced Betti numbers by dimension %s' %
          (n, ', '.join(map(str, ranks)), bettis))
    print('  all in dimension |T| - 1 = %d: %s;  Betti %d;  beta(T)(n - 1) '
          '= %d;  equal: %s' % (len(ranks) - 1, only_top,
                                bettis[len(ranks) - 1], expected,
                                bettis[len(ranks) - 1] == expected))
    print('  trace by number of fixed letters f: %s' %
          dict(sorted(values.items(), reverse=True)))
    print('  permutations tested %d, disagreeing with beta(T)(f - 1), the '
          'sum over c or Statement C: %d  (%.1f s)' %
          (len(group(n)), bad, time.time() - begin),
          flush=True)
    return only_top and bettis[len(ranks) - 1] == expected and not bad


def show_loop():
    """The hole of the smallest shape, written out."""
    bettis, top, cells, kernel = homology(2, (1, 2))
    (free, vector), = kernel
    terms = [(cells[i], a) for i, a in sorted(vector.items())]
    print('The one cycle of n = 2, T = {1, 2}, as signed links '
          '(lower, upper):')
    for (u, w), a in terms:
        print('  %+d  %s < %s' % (a, spell(u), spell(w)))
    swap = (1, 0)
    print('trace of the swap on it: %s' % trace_on_cycles(swap, cells, kernel))


def main(args):
    show_loop()
    print()
    results = [run_case(*parse(c)) for c in args.cases.split(';')]
    print()
    tested = sum(len(group(parse(c)[0])) for c in args.cases.split(';'))
    print('cases %d, permutations tested in all %d, all passed: %s' %
          (len(results), tested, all(results)))


if __name__ == '__main__':
    main(init_parser().parse_args())
