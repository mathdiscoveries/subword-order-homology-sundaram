"""Build the actual posets of words and compare them with beta(T)(n - 1).

For each (n, k) and every nonempty T in [1, k], this computes the Moebius
number of the words with lengths in T, from the subword relation itself,
and tests that (-1)^(|T| - 1) times it equals beta(T)(n - 1). It also counts
the maximal chains through each S and compares with alpha(S)(n - 1).

Run: python -B poset_check.py > poset_check.out
"""
# Standard Library
import argparse
import time
from itertools import combinations

# First Party
from subword import alpha, beta, is_subword, peval, words


def init_parser():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('-c', '--cases', default='2:7,3:5,4:4,5:3,6:3',
                        help='comma-separated n:k pairs')
    parser.add_argument('-p', '--plant', default='2:5',
                        help='n:k for the planted wrong order')
    return parser


def is_factor(u, w):
    """Whether u sits in w as an unbroken block: the planted wrong order."""
    return any(w[i:i + len(u)] == u for i in range(len(w) - len(u) + 1))


def init_poset(n, k, relation=is_subword):
    """Words by length, and for each word the shorter words below it."""
    levels = {r: words(n, r) for r in range(1, k + 1)}
    below = {}
    for s in range(2, k + 1):
        for w in levels[s]:
            below[w] = {
                r: [u for u in levels[r] if relation(u, w)]
                for r in range(1, s)
            }
    return levels, below


def moebius(levels, below, ranks):
    """mu(bottom, top) of the selected words, with bottom and top added."""
    mu = {}
    for r in ranks:
        for w in levels[r]:
            lower = below.get(w, {})
            mu[w] = -1 - sum(mu[u] for q in ranks if q < r
                             for u in lower.get(q, []))
    return -1 - sum(mu.values())


def chain_count(levels, below, ranks):
    """The number of chains with exactly one word at each rank in S."""
    ranks = sorted(ranks)
    count = {w: 1 for w in levels[ranks[0]]}
    for last, r in zip(ranks, ranks[1:]):
        count = {
            w: sum(count[u] for u in below[w][last])
            for w in levels[r]
        }
    return sum(count.values())


def check(n, k, relation=is_subword):
    levels, below = init_poset(n, k, relation)
    bad_mu = bad_chain = sets = 0
    biggest = 0
    for size in range(1, k + 1):
        for ranks in combinations(range(1, k + 1), size):
            sets += 1
            betti = (-1)**(size - 1) * moebius(levels, below, ranks)
            biggest = max(biggest, betti)
            bad_mu += betti != peval(beta(ranks), n - 1)
            bad_chain += chain_count(levels, below,
                                     ranks) != peval(alpha(ranks), n - 1)
    return sum(map(len, levels.values())), sets, bad_mu, bad_chain, biggest


def main(args):
    print('n  k  words  rank sets  Moebius mismatches  chain mismatches  '
          'largest Betti  seconds')
    pairs = failures = 0
    for item in args.cases.split(','):
        n, k = map(int, item.split(':'))
        begin = time.time()
        size, sets, bad_mu, bad_chain, biggest = check(n, k)
        pairs += sets
        failures += bad_mu + bad_chain
        print('%d  %d  %d  %d  %d  %d  %d  %.1f' %
              (n, k, size, sets, bad_mu, bad_chain, biggest,
               time.time() - begin),
              flush=True)
    print('total (n, T) pairs %d, mismatches %d' % (pairs, failures))
    n, k = map(int, args.plant.split(':'))
    _, sets, bad_mu, bad_chain, _ = check(n, k, is_factor)
    print('Planted error, unbroken blocks in place of subwords, n = %d, '
          'k = %d: of %d rank sets, Moebius mismatches %d, chain mismatches '
          '%d' % (n, k, sets, bad_mu, bad_chain))


if __name__ == '__main__':
    main(init_parser().parse_args())
