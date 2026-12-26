"""The objects of this page, built from their definitions, in exact arithmetic.

A word is a tuple of letters 0, 1, ..., n - 1. A polynomial is a list of
integers, the entry at index i being the coefficient of x^i. Homology is
computed over the rationals with Python's Fraction, so no rounding and no
modular step enters. Nothing here imports the paper's other programs.
"""
# Standard Library
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def words(n, length):
    """All words of this length over n letters, in dictionary order."""
    return list(product(range(n), repeat=length))


def spell(word):
    """A word in the letters a, b, c, ..."""
    return ''.join('abcdefgh'[i] for i in word)


def is_subword(u, w):
    """Whether deleting letters of w can leave u."""
    letters = iter(w)
    return all(any(x == y for y in letters) for x in u)


def rank_words(n, ranks):
    """The words whose length is in ranks, shortest first."""
    return [w for r in sorted(ranks) for w in words(n, r)]


def links(n, ranks):
    """The pairs (u, w) of selected words with u below w, u shorter."""
    out = []
    for r, s in combinations(sorted(ranks), 2):
        for w in words(n, s):
            out += [(u, w) for u in words(n, r) if is_subword(u, w)]
    return out


# Polynomials


def padd(p, q):
    out = [0] * max(len(p), len(q))
    for i, a in enumerate(p):
        out[i] += a
    for i, a in enumerate(q):
        out[i] += a
    return out


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def ptrim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def peval(p, x):
    return sum(a * x**i for i, a in enumerate(p))


def pshow(p):
    """A polynomial as text, lowest power first."""
    parts = []
    for i, a in enumerate(p):
        if a == 0:
            continue
        power = '' if i == 0 else 'x' if i == 1 else 'x^%d' % i
        coefficient = '' if a == 1 and i else str(a)
        parts.append(coefficient + power)
    return ' + '.join(parts) if parts else '0'


# The source's polynomials


def run_poly(a, b):
    """N(a, b), the sum of C(b, i) x^i for i from 0 to b - a."""
    return [comb(b, i) for i in range(b - a + 1)]


def alpha(ranks):
    """alpha(S), the product of N over consecutive members of S."""
    out, last = [1], 0
    for s in sorted(ranks):
        out, last = pmul(out, run_poly(last, s)), s
    return out


def subsets(ranks):
    ranks = sorted(ranks)
    for size in range(len(ranks) + 1):
        yield from combinations(ranks, size)


def beta(ranks):
    """beta(T), the alternating sum of alpha(S) over the subsets S of T."""
    out = [0]
    for s in subsets(ranks):
        sign = (-1)**(len(ranks) - len(s))
        out = padd(out, [sign * a for a in alpha(s)])
    return ptrim(out)


# The sequences c


def sequences(k):
    """All c = (c_1, ..., c_k) with 0 <= c_i <= i."""
    return product(*[range(i + 1) for i in range(1, k + 1)])


def descents(c):
    """The positions i with c_i != 0 and c_i >= c_(i+1), with c_(k+1) = 0."""
    tail = tuple(c) + (0, )
    return frozenset(i + 1 for i in range(len(c))
                     if tail[i] != 0 and tail[i] >= tail[i + 1])


def nonzero(c):
    return sum(1 for v in c if v != 0)


def with_descents(ranks):
    """The sequences of length max(T) whose descent set is exactly T."""
    target = frozenset(ranks)
    return [
        c for c in sequences(max(ranks)) if descents(c) == target
    ]


def descent_poly(ranks):
    """The sum of x^nz(c) over the sequences with descent set T."""
    out = [0] * (max(ranks) + 1)
    for c in with_descents(ranks):
        out[nonzero(c)] += 1
    return ptrim(out)


# Permutations and characters


def fixed(g):
    return sum(1 for i, v in enumerate(g) if i == v)


def act(g, word):
    return tuple(g[i] for i in word)


def group(n):
    return list(permutations(range(n)))


def falling(f, d):
    out = 1
    for i in range(d):
        out *= f - i
    return out


def g_table(top):
    """g(k, d), from (f - 1)^k = sum over d of g(k, d) (f)_d."""
    out = {(0, 0): 1}
    for k in range(1, top + 1):
        for d in range(k + 1):
            out[k, d] = out.get((k - 1, d - 1), 0) + (d - 1) * out.get(
                (k - 1, d), 0)
    return out


def a_coefficients(ranks):
    """{d: a_d(T)} for d from 2 to max(T)."""
    poly = beta(ranks)
    table = g_table(len(poly) - 1)
    return {
        d: sum(b * table.get((k, d), 0) for k, b in enumerate(poly))
        for d in range(2, len(poly))
    }


# Homology of the order complex


def chains(n, ranks):
    """{d: chains of d + 1 words}, d = -1 being the one empty chain."""
    below = {}
    for u, w in links(n, ranks):
        below.setdefault(w, []).append(u)
    out = {-1: [()]}
    current = [(w, ) for w in rank_words(n, ranks)]
    d = 0
    while current:
        out[d] = current
        grown = [(u, ) + chain for chain in current
                 for u in below.get(chain[0], [])]
        current, d = grown, d + 1
    return out


def boundary(chain):
    """{face: sign} of a chain, deleting one word at a time."""
    out = {}
    for i in range(len(chain)):
        face = chain[:i] + chain[i + 1:]
        out[face] = out.get(face, 0) + (-1)**i
    return out


def echelon(columns):
    """Reduce sparse columns; return the pivots and each column's kernel.

    columns is a list of {row: value}. The result is (rank, kernel), where
    kernel is a list of {column index: Fraction} spanning the null space,
    each with a 1 at its own free column and 0 at the other free columns.
    """
    pivots, free = {}, []
    # record[j] writes reduced column j in terms of the original columns
    for j, column in enumerate(columns):
        v = {r: Fraction(a) for r, a in column.items() if a}
        record = {j: Fraction(1)}
        while v:
            r = min(v)
            if r not in pivots:
                break
            u, used = pivots[r]
            factor = v[r] / u[r]
            for key, a in u.items():
                value = v.get(key, 0) - factor * a
                if value:
                    v[key] = value
                else:
                    v.pop(key, None)
            for key, a in used.items():
                value = record.get(key, 0) - factor * a
                if value:
                    record[key] = value
                else:
                    record.pop(key, None)
        if v:
            pivots[min(v)] = (v, record)
        else:
            free.append((j, record))
    return len(pivots), reduce_kernel(free)


def reduce_kernel(free):
    """Clear every free column from every other kernel vector."""
    indices = [j for j, _ in free]
    vectors = [dict(v) for _, v in free]
    for i, j in enumerate(indices):
        scale = vectors[i][j]
        vectors[i] = {key: a / scale for key, a in vectors[i].items()}
        for m in range(len(vectors)):
            if m == i or j not in vectors[m]:
                continue
            factor = vectors[m][j]
            for key, a in vectors[i].items():
                value = vectors[m].get(key, 0) - factor * a
                if value:
                    vectors[m][key] = value
                else:
                    vectors[m].pop(key, None)
    return list(zip(indices, vectors))


def boundary_columns(cells, faces):
    """The boundary map from cells to faces, as sparse columns."""
    where = {face: i for i, face in enumerate(faces)}
    return [{where[f]: s
             for f, s in boundary(c).items() if s} for c in cells]


def homology(n, ranks):
    """Betti numbers by dimension, and the cycles of the top dimension.

    Returns (bettis, top, cells, kernel); bettis maps each dimension d from
    -1 to top to the dimension of reduced homology in that degree.
    """
    complex_ = chains(n, ranks)
    top = max(complex_)
    ranks_of = {-1: 0}  # rank of the map from degree d to degree d - 1
    kernel = None
    for d in range(0, top + 1):
        rank, found = echelon(
            boundary_columns(complex_[d], complex_[d - 1]))
        ranks_of[d] = rank
        if d == top:
            kernel = found
    ranks_of[top + 1] = 0
    bettis = {
        d: len(complex_[d]) - ranks_of[d] - ranks_of[d + 1]
        for d in range(-1, top + 1)
    }
    return bettis, top, complex_[top], kernel


def trace_on_cycles(g, cells, kernel):
    """The trace of g on the space of top cycles, exactly.

    Each kernel vector has 1 at its own free column and 0 at the others,
    so the coordinate of g(v) along that vector is g(v) at that column.
    """
    where = {c: i for i, c in enumerate(cells)}
    moved = [where[tuple(act(g, w) for w in c)] for c in cells]
    total = Fraction(0)
    for j, vector in kernel:
        image = {moved[i]: a for i, a in vector.items()}
        total += image.get(j, 0)
    return total
