"""Generate the paper's numerical evidence using exact integer arithmetic."""

# Standard Library
import json
from math import comb, factorial
from pathlib import Path
import re

# First Party
from ouropen_emit import Emitter
import subword_math as sm


def polynomial(coeffs):
    terms = []
    for degree, coeff in enumerate(coeffs):
        if not coeff:
            continue
        if degree == 0:
            terms.append(str(coeff))
            continue
        power = 'x' if degree == 1 else f'x^{{{degree}}}'
        terms.append(power if coeff == 1 else f'{coeff}{power}')
    return '+'.join(terms)


def box_example():
    import subword_math as sm

    T, k, x = (1, 3, 5), 6, 2
    lhs = sm.peval(sm.beta(T), x)
    rhs = sum(x**sm.nz(c)
              for c in sm.bounded_seqs(k)
              if sm.descents(c) == T)
    assert lhs == rhs
    return lhs, rhs


def enumerate_sequences(out):
    total = 0
    for k in range(1, 9):
        tally = sm.descent_tally(k)
        count = sum(sum(poly) for poly in tally.values())
        total += count
        sets = list(sm.nonempty_rank_sets(k))
        out.check(f'descent tally at k={k}', count == factorial(k + 1)
                  and len(tally) == len(sets) + 1 and tally[()] == [1]
                  and all(tally[t] == sm.beta(t) for t in sets))
    out.emit('seq_total', total)
    out.emit('enum_sets', len(sets))
    out.check('log-concavity through rank eight',
              all(sm.log_concave(tally[t]) for t in sets))

    lhs, rhs = box_example()
    ranks = (1, 3, 5)
    out.check('two evaluations in the introduction', lhs == rhs)
    out.emit('box_value', lhs)
    q = sm.beta(ranks)[len(ranks):]
    disc = sm.discriminant(q)
    out.check('non-real pair after removing the zero roots',
              len(q) == 3 and q[-1] > 0 and disc < 0)
    out.emit('quadratic', polynomial(q))
    out.emit('discriminant', disc)
    return tally


def table_rows(out, tally):
    rows = []
    for k in range(1, 8):
        ranks = tuple(range(1 if k % 2 else 2, k + 1, 2))
        b = sm.beta(ranks)
        a = sm.a_list(ranks)
        out.check(f'table polynomial and character at rank {k}',
                  b == tally[ranks] and all(
                      sm.peval(b, f - 1) + (-1)**len(ranks) * (f - 1)
                      == sum(v * sm.falling(f, d)
                             for d, v in enumerate(a, 2))
                      for f in range(k + 1)))
        t = ','.join(map(str, ranks))
        vals = '$' + ', '.join(map(str, a)) + '$' if a else 'none'
        rows.append(rf'$\{{{t}\}}$ & $' + polynomial(b) + '$ & ' + vals
                    + r'\\')
    out.emit_table('values', '\n'.join(rows))


def boundary_checks(out):
    sets = list(sm.nonempty_rank_sets(6))
    for t in sets:
        b = sm.beta(t)
        out.check(f'boundary coefficients and zero sets {t}',
                  b[len(t)] == sm.valid_label_tuples_count(t)
                  and b[max(t)] == sm.count_perms_with_des(max(t), t[:-1])
                  and b == sm.zero_set_expansion(6, t))
    out.emit('boundary_sets', len(sets))
    intervals = [(r, k - r) for k in range(1, 9) for r in range(1, k + 1)]
    out.check('interval formula', all(
        sm.beta(sm.rank_interval(r, s)) == sm.interval_beta(r, s)
        for r, s in intervals))
    out.emit('intervals', len(intervals))
    pairs = [(k, r) for k in range(2, 9 + 1) for r in range(1, k)]
    out.check('one missing rank', all(
        sm.beta(sm.without_rank(k, r))
        == [0] * (k - 1) + [comb(k, r), comb(k, r) - 1] for k, r in pairs))
    out.emit('missing_pairs', len(pairs))
    row = [sm.g_coeff(6, d) for d in range(7)]
    out.check('falling-factorial coefficients by interpolation', all(
        sum(v * sm.falling(f, d) for d, v in enumerate(row)) == (f - 1)**6
        for f in range(len(row))))
    out.emit('g_row', ', '.join(map(str, row)))


def alternating_checks(out):
    total = 0
    for m in range(5):
        direct = sm.kitaev_remmel_A(m)
        out.check(f'direct up-down enumeration at m={m}',
                  direct == sm.beta(sm.odd_ranks(m))
                  and sum(direct) == sm.euler_num(2 * m))
        total += sum(direct)
    out.emit('updown_total', total)
    indices = range(6)
    for m in indices:
        odd = sm.odd_poly_recurrence(m)
        even = sm.even_poly_recurrence(m)
        euler = sm.euler_num(2 * m)
        out.check(f'odd recurrence and Euler evaluation at m={m}',
                  odd == sm.beta(sm.odd_ranks(m)) and sum(odd) == euler)
        out.check(f'even recurrence and Euler evaluation at m={m}',
                  even == sm.beta(sm.even_ranks(m))
                  and sum(even) == (2 * m + 1) * euler)
    out.emit('indices', len(indices))
    out.emit('euler_order', 2 * m)
    out.emit('even_multiplier', 2 * m + 1)
    out.emit('odd_value', sum(odd))
    out.emit('even_value', sum(even))


def archive_checks(out):
    records = Path('records')
    a = (records / 'statement_a.out').read_text()
    direct, transfer = a.split('Route 2:')
    transfer = transfer.split('Planted error:')[0]
    for part, flag in [(direct, '0'), (transfer, 'True')]:
        rows = [line.split() for line in part.splitlines()
                if line[:1].isdigit()]
        out.check('archived ' + ('enumeration' if part == direct else 'transfer'),
                  bool(rows) and all(
                      int(k) == i and int(n) == factorial(i + 1)
                      and int(sets) == 2**i - 1 and bad == '0' and ok == flag
                      for i, (k, n, sets, bad, ok, _) in enumerate(rows, 1)))
        k, n, sets = map(int, rows[-1][:3])
        if part == direct:
            out.emit('arch_enum_k', k)
            out.emit('arch_sequences', n)
        else:
            out.emit('arch_transfer_k', k)
            out.emit('arch_transfer_sets', sets)

    hom = (records / 'homology_check.out').read_text()
    cases, traces = map(int, re.search(
        r'cases (\d+), permutations tested in all (\d+), all passed: True',
        hom).groups())
    passes = re.findall(r'all in dimension .*?equal: True', hom)
    counts = re.findall(r'permutations tested (\d+), .*?Statement C: 0 ', hom)
    out.check('archived Betti numbers and traces',
              cases == len(passes) == len(counts)
              and traces == sum(map(int, counts)))
    out.emit('arch_cases', cases)
    out.emit('arch_traces', traces)

    poset = (records / 'poset_check.out').read_text()
    pairs = int(re.search(r'total \(n, T\) pairs (\d+), mismatches 0',
                          poset).group(1))
    sizes = re.findall(r'^\d+\s+\d+\s+\d+\s+(\d+)\s+0\s+0\s+', poset, re.M)
    out.check('archived Moebius and chain counts', pairs == sum(map(int, sizes)))
    out.emit('arch_poset_pairs', pairs)

    c = (records / 'statement_c.out').read_text()
    sets, k = map(int, re.search(
        r'Statement C: (\d+) rank sets in \[1, (\d+)\], n = 2 to 9: '
        r'a negative a_d in 0 sets; character mismatches 0', c).groups())
    out.check('archived character truncation and signs', sets == 2**k - 1)
    out.emit('arch_char_sets', sets)
    out.emit('arch_char_k', k)


def proof_counts(out):
    claims = json.loads(Path('trust-boundary.json').read_text())['claims']
    lean_ids = {c['id'] for c in claims if c['tier'] == 'lean_kernel'}
    out.check('kernel claims present in trust boundary', len(lean_ids) > 0)
    main = [c['tier'] for c in claims if c['in_main']]
    lean, written = main.count('lean_kernel'), main.count('written')
    out.check('main results by proof method', len(main) == lean + written)
    out.emit('main_lean', lean)
    out.emit('main_total', len(main))
    out.emit('main_written', written)


def main():
    out = Emitter()
    tally = enumerate_sequences(out)
    table_rows(out, tally)
    boundary_checks(out)
    alternating_checks(out)
    archive_checks(out)
    proof_counts(out)
    out.save()


if __name__ == '__main__':
    main()
