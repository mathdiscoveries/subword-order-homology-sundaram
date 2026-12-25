#!/usr/bin/env python3
"""Section 1 Discovery and Proof Architecture: (i) what was found, (ii) how
it was found, (iii) how each part is proved, at 1:1 print scale for a
full-width figure (7.0 in x 4.05 in).

The proof-tier counts in the footer are read from trust-boundary.json, not
typed, and printed to discovery_architecture.out.

Run: python3 figures/make_discovery_architecture.py
"""

# Standard Library
from collections import Counter
import json
from pathlib import Path

# Third Party
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
NAVY = '#1B4F72'
DARK = '#163A54'
GOLD = '#D49B1A'
TINT = '#EDF3F7'
PANEL = '#F2F4F6'
INK = '#1A1A1A'
MUTED = '#4A5568'
WHITE = '#FFFFFF'
W, H = 7.0, 4.10
FS = 8.0

TIER_STYLE = {
    'Lean kernel': (NAVY, WHITE, True),
    'Written': ('#4A5568', WHITE, True),
    'Unsettled': (PANEL, MUTED, False),
}

ROWS = [
    ('Descent identity: beta(T) =\nsum of x^nz(c), Des(c) = T',
     'small cases tabulated,\nsequence model guessed', 'Lean kernel',
     'every k and every T\n(Section 3.1)'),
    ('Conjecture 1.1 for every\nn ≥ 2 and nonempty T',
     'Theorem 1 inserted into\nSundaram\'s reduction', 'Written',
     'Lean ring identity;\ncited topology (3.2)'),
    ('Conjecture 1.2 for every\nn ≥ 2 and nonempty T',
     'falling-factorial\nexpansion of (f-1)^m', 'Written',
     'Lean character identity;\nmodule step (3.3)'),
    ('Theorem 7.1(1) omits $h_n$\nfrom the support of $\\mathrm{ch}\\,H(T)$',
     "Sundaram's proof gives\n" r'$[h_n]\,\mathrm{ch}\,H(T)=(-1)^{|T|}$', 'Written',
     'Lean value at -1;\nFrobenius step (3.4)'),
    ('Boundary coeffs, intervals\n[r, r+s] & one deleted rank',
     'shifted rank-code bijection\nand sequence specialization', 'Lean kernel',
     'recovers Sundaram Thms\n3.7, 4.2 & Prop 4.3 (App. A)'),
    ('Zero-set expansion, odd/even\nrecurrences & $P_m = A_{2m}$',
     'partitioning by zero set Z\nand max-element recursion', 'Lean kernel',
     'every $m \\geq 0$; $E_{2m}$ and\n$(2m+1)E_{2m}$ (App. B)'),
    ('Table 1 $\\beta(T)$ and $a_d(T)$:\nall displayed entries in Lean',
     'exact kernel evaluation of\nbetaCoeff and aCoeff', 'Lean kernel',
     'zero axioms beyond\nLean core (Section 4)'),
    ('Log-concavity of\nevery beta(T)', 'all rank sets\ninside [1, 8]',
     'Unsettled', 'open problem\n(Section 6)'),
]


def tier_counts():
    claims = json.loads((HERE.parent / 'trust-boundary.json').read_text(
        encoding='utf-8'))['claims']
    return Counter(c['tier'] for c in claims)


def pill(ax, x, y, text):
    face, ink, _ = TIER_STYLE[text]
    ax.add_patch(FancyBboxPatch((x, y - 0.022), 0.148, 0.044,
                                boxstyle='round,pad=0.0,rounding_size=0.010',
                                linewidth=0.0,
                                facecolor=face, transform=ax.transAxes))
    ax.text(x + 0.074, y, text, ha='center', va='center', fontsize=FS,
            color=ink, fontweight='bold', transform=ax.transAxes)


def main():
    counts = tier_counts()
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    cols = [0.010, 0.312, 0.565]
    heads = ['(i) What was found', '(ii) How it was found',
             '(iii) How it is proved']
    ax.add_patch(FancyBboxPatch((0.004, 0.916), 0.992, 0.072,
                                boxstyle='round,pad=0.0,rounding_size=0.01',
                                linewidth=0, facecolor=NAVY,
                                transform=ax.transAxes))
    for x, head in zip(cols, heads):
        ax.text(x + 0.006, 0.952, head, ha='left', va='center',
                fontsize=FS + 1, color=WHITE, fontweight='bold',
                transform=ax.transAxes)
    top, step = 0.858, 0.098
    for i, (found, how, tier, note) in enumerate(ROWS):
        y = top - i * step
        if i % 2 == 0:
            ax.add_patch(FancyBboxPatch(
                (0.004, y - step / 2 + 0.005), 0.992, step - 0.010,
                boxstyle='round,pad=0.0,rounding_size=0.007', linewidth=0,
                facecolor=TINT, transform=ax.transAxes))
        ax.text(cols[0] + 0.006, y, found, ha='left', va='center',
                fontsize=FS, color=INK, transform=ax.transAxes,
                linespacing=1.14)
        ax.text(cols[1] + 0.006, y, how, ha='left', va='center',
                fontsize=FS, color=INK, transform=ax.transAxes,
                linespacing=1.14)
        pill(ax, cols[2] + 0.004, y, tier)
        ax.text(cols[2] + 0.168, y, note, ha='left', va='center',
                fontsize=FS, color=MUTED if tier == 'Unsettled' else INK,
                transform=ax.transAxes, linespacing=1.14)
    footer = ('Claim ledger (Section 5): %d Lean kernel, %d written, %d open.'
              '\nWritten steps cite Bj\u00f6rner, Bj\u00f6rner\u2013Wachs, Stanley and '
              'Sundaram as printed.' % (counts['lean_kernel'],
                                         counts['written'], counts['open']))
    ax.text(0.5, 0.048, footer, ha='center', va='center', fontsize=FS,
            color=DARK, transform=ax.transAxes, linespacing=1.2)
    out = HERE / 'discovery_architecture.png'
    fig.savefig(out, dpi=300)
    lines = ['discovery_architecture.png  %.2f in x %.2f in at 300 DPI'
             % (W, H), footer]
    (HERE / 'discovery_architecture.out').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
