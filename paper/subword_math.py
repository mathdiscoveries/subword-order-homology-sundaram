"""Exact integer model of the paper's objects, shared by compute.py and the figures.

Holds no number the paper prints: every function computes from its arguments
using exact integer arithmetic (zero floats). Polynomials are trimmed
coefficient lists (index = degree) of ints.
"""

# Standard Library
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, prod


def trim(p):
    out = list(p)
    while out and out[-1] == 0:
        out.pop()
    return out


def padd(p, q):
    out = [0] * max(len(p), len(q))
    for i, c in enumerate(p):
        out[i] += c
    for i, c in enumerate(q):
        out[i] += c
    return trim(out)


def pscale(c, p):
    return trim([c * a for a in p]) if c else []


def pshift(p, s):
    assert isinstance(s, int) and s >= 0
    return ([0] * s + list(p)) if p else []


def pmul(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def peval(p, x):
    return sum(c * x**i for i, c in enumerate(p))


def n_poly(a, b):
    """N(a, b)(x): the sum of C(b, i) x^i over i with a + i <= b."""
    assert isinstance(a, int) and isinstance(b, int) and a >= 0 and b >= 0
    return trim([comb(b, i) for i in range(b - a + 1)]) if a <= b else []


def alpha(S):
    S = tuple(S)
    assert all(isinstance(s, int) and s >= 1 for s in S)
    assert all(S[i] < S[i + 1] for i in range(len(S) - 1))
    out = [1]
    for a, b in zip((0, ) + S, S):
        out = pmul(out, n_poly(a, b))
    return out


def beta(T):
    """beta(T)(x): the alternating sum of alpha(S) over S contained in T."""
    T = tuple(T)
    assert all(isinstance(t, int) and t >= 1 for t in T)
    assert all(T[i] < T[i + 1] for i in range(len(T) - 1))
    out = []
    for r in range(len(T) + 1):
        for S in combinations(T, r):
            sign = (-1)**(len(T) - r)
            out = padd(out, [sign * c for c in alpha(S)])
    return out


def bounded_seqs(k):
    """C_k: the sequences (c_1, ..., c_k) with 0 <= c_i <= i."""
    assert isinstance(k, int) and k >= 0
    return product(*(range(i + 1) for i in range(1, k + 1)))


def descents(c):
    """Des(c): positions i with c_i != 0 and c_i >= c_{i+1}, c_{k+1} = 0."""
    ext = tuple(c) + (0, )
    return tuple(i + 1 for i in range(len(c)) if ext[i] and ext[i] >= ext[i + 1])


def nz(c):
    return sum(1 for v in c if v)


def descent_tally(k):
    """{T: polynomial sum of x^nz(c) over c in C_k with Des(c) = T}."""
    assert isinstance(k, int) and k >= 0
    tally = Counter()
    for c in bounded_seqs(k):
        tally[descents(c), nz(c)] += 1
    out = {}
    for (T, d), count in tally.items():
        poly = out.setdefault(T, [])
        poly.extend([0] * (d + 1 - len(poly)))
        poly[d] += count
    return {T: trim(p) for T, p in out.items()}


def nonempty_rank_sets(k):
    assert isinstance(k, int) and k >= 1
    for r in range(1, k + 1):
        yield from combinations(range(1, k + 1), r)


def g_coeff(m, d):
    """(f - 1)^m = sum_d g(m, d) (f)_d, by the recursion of Section 1."""
    assert isinstance(m, int) and isinstance(d, int) and m >= 0 and d >= 0
    table = {(0, 0): 1}
    for mm in range(m + 1):
        for dd in range(m + 2):
            if mm == 0:
                table[0, dd] = int(dd == 0)
            elif dd == 0:
                table[mm, 0] = -table[mm - 1, 0]
            else:
                table[mm, dd] = (table[mm - 1, dd - 1]
                                 + (dd - 1) * table[mm - 1, dd])
    return table.get((m, d), 0)


def falling(f, d):
    assert isinstance(d, int) and d >= 0
    return prod(f - j for j in range(d))


def a_coeff(T, d):
    assert isinstance(d, int) and d >= 0
    b = beta(T)
    return sum(bm * g_coeff(m, d) for m, bm in enumerate(b))


def a_list(T):
    """[a_2(T), ..., a_m(T)] with m = max T, the last nonzero index."""
    T = tuple(T)
    assert len(T) >= 1
    return trim([a_coeff(T, d) for d in range(2, max(T) + 1)])


def log_concave(p):
    """No internal zeros and b_d^2 >= b_{d-1} b_{d+1} on the support."""
    assert p
    lo = next(i for i, c in enumerate(p) if c)
    q = p[lo:]
    return all(c > 0 for c in q) and all(
        q[i]**2 >= q[i - 1] * q[i + 1] for i in range(1, len(q) - 1))


def discriminant(p):
    """Discriminant of a quadratic c0 + c1 x + c2 x^2."""
    c0, c1, c2 = p
    return c1 * c1 - 4 * c0 * c2


def without_rank(k, r):
    assert isinstance(k, int) and isinstance(r, int) and 1 <= r < k
    return tuple(i for i in range(1, k + 1) if i != r)


def rank_interval(r, s):
    """Consecutive rank interval [r, r + 1, ..., r + s]."""
    assert isinstance(r, int) and isinstance(s, int) and r >= 1 and s >= 0
    return tuple(range(r, r + s + 1))


def interval_beta(r, s):
    """Sundaram Theorem 3.7 closed form: b_d([r, r+s]) = C(r+s, d) C(d-1, s)."""
    assert isinstance(r, int) and isinstance(s, int) and r >= 1 and s >= 0
    return trim([
        comb(r + s, d) * comb(d - 1, s) if d >= s + 1 else 0
        for d in range(r + s + 1)
    ])


def valid_label_tuples_count(T):
    """Count (y_1, ..., y_q) with 1 <= y_j <= t_j and y_{j+1} <= y_j when t_{j+1} = t_j + 1."""
    T = tuple(T)
    assert all(isinstance(t, int) and t >= 1 for t in T)
    assert all(T[i] < T[i + 1] for i in range(len(T) - 1))

    def rec(idx, cap):
        if idx == len(T):
            return 1
        hi = T[idx] if cap is None else min(T[idx], cap)
        total = 0
        for y in range(1, hi + 1):
            next_cap = y if (idx + 1 < len(T) and T[idx + 1] == T[idx] + 1) else None
            total += rec(idx + 1, next_cap)
        return total

    return rec(0, None)


def perm_descents(sigma):
    """Standard descent set {i in [1, m-1] : sigma_i > sigma_{i+1}} of a permutation."""
    return tuple(i + 1 for i in range(len(sigma) - 1) if sigma[i] > sigma[i + 1])


def count_perms_with_des(m, D):
    """#{sigma in S_m : Des(sigma) = D}, computed by inclusion-exclusion on multinomials."""
    assert isinstance(m, int) and m >= 0
    D = tuple(D)
    assert all(1 <= d < m for d in D)
    assert all(D[i] < D[i + 1] for i in range(len(D) - 1))
    total = 0
    for r in range(len(D) + 1):
        for S in combinations(D, r):
            sign = (-1)**(len(D) - r)
            cuts = (0, ) + S + (m, )
            # Multinomial m! / prod (cuts[j+1] - cuts[j])!
            ways = 1
            rem = m
            for a, b in zip(cuts, cuts[1:]):
                block = b - a
                ways *= comb(rem, block)
                rem -= block
            total += sign * ways
    return total


def nonzero_runs(k, Z):
    """Maximal contiguous nonzero runs (a, L) of [1, ..., k] \\ Z."""
    assert isinstance(k, int) and k >= 0
    Z = tuple(Z)
    assert all(1 <= z <= k for z in Z)
    assert all(Z[i] < Z[i + 1] for i in range(len(Z) - 1))
    runs = []
    prev = 0
    for z in Z:
        if prev + 1 < z:
            runs.append((prev, z - prev - 1))
        prev = z
    if prev < k:
        runs.append((prev, k - prev))
    return runs


def zero_set_expansion(k, T):
    """Theorem F: sum over admissible zero sets Z in [1, k] \\ T."""
    assert isinstance(k, int) and k >= 0
    T = tuple(T)
    Tset = set(T)
    assert all(1 <= t <= k for t in T)
    assert all(T[i] < T[i + 1] for i in range(len(T) - 1))
    out = [0] * (k + 1)
    avail = [i for i in range(1, k + 1) if i not in Tset]
    for r in range(len(avail) + 1):
        for Z in combinations(avail, r):
            runs = nonzero_runs(k, Z)
            if all((a + L) in Tset for a, L in runs):
                w = 1
                for a, L in runs:
                    rel_d = tuple(t - a for t in T if a < t < a + L)
                    w *= comb(a + L, L) * count_perms_with_des(L, rel_d)
                out[k - len(Z)] += w
    return trim(out)


def euler_num(n):
    """Exact Euler zigzag number E_n via Andre's recurrence 2 E_{n+1} = sum C(n, j) E_j E_{n-j}."""
    assert isinstance(n, int) and n >= 0
    E = [1]
    if n >= 1:
        E.append(1)
    for m in range(1, n):
        s = sum(comb(m, j) * E[j] * E[m - j] for j in range(m + 1))
        assert s % 2 == 0
        E.append(s // 2)
    return E[n]


def odd_ranks(m):
    assert isinstance(m, int) and m >= 0
    return tuple(2 * j + 1 for j in range(m))


def even_ranks(m):
    assert isinstance(m, int) and m >= 0
    return tuple(2 * j + 2 for j in range(m))


def odd_poly_recurrence(m):
    """P_m(x) = beta({1, 3, ..., 2m-1})(x) from Theorem G recurrence."""
    assert isinstance(m, int) and m >= 0
    P = [[1]]
    for n in range(1, m + 1):
        cur = []
        for j in range(1, n + 1):
            coeff = comb(2 * n - 1, 2 * j - 1) * euler_num(2 * j - 1)
            cur = padd(cur, pshift(pscale(coeff, P[n - j]), 2 * j - 1))
        P.append(cur)
    return P[m]


def even_poly_recurrence(m):
    """Q_m(x) = beta({2, 4, ..., 2m})(x) from Theorem H recurrence."""
    assert isinstance(m, int) and m >= 0
    Q = [[1]]
    for n in range(1, m + 1):
        cur = pshift([euler_num(2 * n)], 2 * n)
        for j in range(1, n + 1):
            coeff = comb(2 * n, 2 * j - 1) * euler_num(2 * j - 1)
            cur = padd(cur, pshift(pscale(coeff, Q[n - j]), 2 * j - 1))
        Q.append(cur)
    return Q[m]


def is_up_down(sigma):
    """Up-down alternating permutation: sigma_1 < sigma_2 > sigma_3 < ..."""
    for i in range(len(sigma) - 1):
        if i % 2 == 0:
            if not (sigma[i] < sigma[i + 1]):
                return False
        else:
            if not (sigma[i] > sigma[i + 1]):
                return False
    return True


def mmp1000(sigma):
    """Quadrant marked mesh pattern statistic mmp^{(1,0,0,0)}(sigma) = n - rlmax(sigma)."""
    n = len(sigma)
    return sum(1 for i in range(n) if any(sigma[j] > sigma[i] for j in range(i + 1, n)))


def kitaev_remmel_A(m):
    """Direct enumeration of A_{2m}(x) = sum_{sigma in UD_{2m}} x^{mmp^{(1,0,0,0)}(sigma)}."""
    assert isinstance(m, int) and 0 <= m <= 5
    if m == 0:
        return [1]
    out = [0] * (2 * m + 1)
    for sigma in permutations(range(2 * m)):
        if is_up_down(sigma):
            out[mmp1000(sigma)] += 1
    return trim(out)
