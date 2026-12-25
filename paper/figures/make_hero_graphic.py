#!/usr/bin/env python3
"""Page-1 hero banner: rank selection, the alternating sum, the descent
model and the module it gives, at 1:1 print scale (6.51 in x 1.60 in).

The sequences of panel 3 are enumerated here, not typed: the script lists
every c in C_3 with Des(c) = {1, 3}, verifies beta({1, 3}) = A_4 against
Kitaev-Remmel enumeration, and writes hero_graphic.out.

Run: python3 figures/make_hero_graphic.py
"""

# Standard Library
from pathlib import Path
import sys

# Third Party
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

# First Party
import subword_math as sm  # noqa: E402

NAVY = '#1B4F72'
GOLD = '#D49B1A'
TINT = '#EDF3F7'
AMBER = '#FDF6E7'
INK = '#1A1A1A'
MUTED = '#4A5568'
W, H = 6.51, 1.60
FS = 8.0


def panel(ax, x0, w, title, gold=False):
    box = FancyBboxPatch((x0, 0.06), w, 0.88,
                         boxstyle='round,pad=0.0,rounding_size=0.03',
                         linewidth=0.9, edgecolor=GOLD if gold else NAVY,
                         facecolor=AMBER if gold else TINT,
                         transform=ax.transAxes)
    ax.add_patch(box)
    ax.text(x0 + w / 2, 0.86, title, ha='center', va='center',
            fontsize=FS + 0.4, fontweight='bold', color=NAVY,
            transform=ax.transAxes)


def arrow(ax, x0, x1):
    ax.add_patch(FancyArrowPatch((x0, 0.5), (x1, 0.5),
                                 arrowstyle='-|>', mutation_scale=9,
                                 linewidth=1.0, color=NAVY,
                                 transform=ax.transAxes))


def word_panel(ax, x0, w):
    panel(ax, x0, w, 'Rank selection')
    rows = [('words over n letters', 0.66, INK),
            ('keep lengths in T', 0.49, INK),
            ('u below w: u is a', 0.30, MUTED),
            ('subword of w', 0.16, MUTED)]
    for text, y, color in rows:
        ax.text(x0 + w / 2, y, text, ha='center', va='center', fontsize=FS,
                color=color, transform=ax.transAxes)


def sum_panel(ax, x0, w):
    panel(ax, x0, w, 'Alternating sum')
    ax.text(x0 + w / 2, 0.63,
            r'$\beta(T)=\sum_{S\subseteq T}\pm\,\alpha(S)$',
            ha='center', va='center', fontsize=FS + 0.4, color=INK,
            transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.39, r'$\alpha(S)=\prod_j N(s_{j-1},s_j)$',
            ha='center', va='center', fontsize=FS + 0.4, color=INK,
            transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.16, 'signs hide positivity',
            ha='center', va='center', fontsize=FS, color=MUTED,
            style='italic', transform=ax.transAxes)


def descent_panel(ax, x0, w, seqs):
    panel(ax, x0, w, 'Descent model', gold=True)
    ax.text(x0 + w / 2, 0.66,
            r'$\beta(T)=\sum_{\mathrm{Des}(c)=T}x^{\mathrm{nz}(c)}$',
            ha='center', va='center', fontsize=FS + 0.4, color=INK,
            transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.45, r'$T=\{1,3\}$ in $C_3$:', ha='center',
            va='center', fontsize=FS, color=INK, transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.31, '  '.join(''.join(map(str, c)) for c in seqs),
            ha='center', va='center', fontsize=FS, color=INK,
            transform=ax.transAxes)
    poly = sm.beta((1, 3))
    assert poly == sm.kitaev_remmel_A(2)
    terms = ' + '.join(f'{c}x^{{{d}}}' for d, c in enumerate(poly) if c)
    ax.text(x0 + w / 2, 0.15, f'$\\beta(T)={terms}=A_4(x)$',
            ha='center', va='center', fontsize=FS, color=NAVY,
            transform=ax.transAxes)


def module_panel(ax, x0, w):
    panel(ax, x0, w, 'Homology module')
    ax.text(x0 + w / 2, 0.63,
            r'$H(T)\cong\bigoplus_{\mathrm{Des}(c)=T}V^{\otimes\mathrm{nz}(c)}$',
            ha='center', va='center', fontsize=FS + 0.4, color=INK,
            transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.38, r'$V=S_{(n-1,1)}$; $P_m=A_{2m}$',
            ha='center', va='center', fontsize=FS, color=INK,
            transform=ax.transAxes)
    ax.text(x0 + w / 2, 0.17, 'Conjectures 1.1 and 1.2',
            ha='center', va='center', fontsize=FS, color=NAVY,
            fontweight='bold', transform=ax.transAxes)


def main():
    seqs = [c for c in sm.bounded_seqs(3) if sm.descents(c) == (1, 3)]
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    widths = [0.228, 0.228, 0.256, 0.248]
    gap = (1 - sum(widths) - 0.004) / 3
    x = 0.002
    for i, (fn, w) in enumerate(zip(
            [word_panel, sum_panel, descent_panel, module_panel], widths)):
        if fn is descent_panel:
            fn(ax, x, w, seqs)
        else:
            fn(ax, x, w)
        if i < 3:
            arrow(ax, x + w + 0.002, x + w + gap - 0.002)
        x += w + gap
    out = HERE / 'hero_graphic.png'
    fig.savefig(out, dpi=300)
    lines = ['hero_graphic.png  %.2f in x %.2f in at 300 DPI' % (W, H),
             'sequences c in C_3 with Des(c) = {1, 3}: '
             + ', '.join(''.join(map(str, c)) for c in seqs),
             'beta({1, 3}) = A_4(x) coefficients: %s' % sm.beta((1, 3))]
    (HERE / 'hero_graphic.out').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
