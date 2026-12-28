"""18 Aralık sunumu için Türkçe grafikler. progress_figures.py ile aynı stil ve aynı sonuç dosyaları."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
G3 = HERE.parent
sys.path.insert(0, str(G3 / 'src'))
OUT = G3 / 'outputs'
FIG = HERE / 'figures'

PAPER, INK, WINE, OCHRE, GRID = '#FCF8F0', '#412D24', '#772330', '#A9622F', '#DFD2C2'
BRANCH = {'criminal': WINE, 'civil': OCHRE}
TR = {'criminal': 'Ceza', 'civil': 'Hukuk', 'overall': 'Genel'}
STYLE = {'figure.facecolor': PAPER, 'savefig.facecolor': PAPER, 'axes.facecolor': PAPER,
         'font.family': 'serif', 'font.serif': ['Georgia', 'DejaVu Serif'], 'font.size': 14,
         'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': INK, 'ytick.color': INK,
         'xtick.major.size': 0, 'ytick.major.size': 0, 'axes.grid': False,
         **{'axes.spines.' + side: False for side in ('top', 'bottom', 'left', 'right')}}


def num(v, d=2):
    return f'{v:.{d}f}'.replace('.', ',')


def pct(v, d=0):
    return '%' + num(v * 100, d)


PCT = FuncFormatter(lambda v, _: pct(v))


def interval(ax, y, v, lo, hi, color):
    if np.isfinite([lo, hi, v]).all():
        ax.hlines(y, lo, hi, color=color, lw=3)
        ax.vlines([lo, hi], y - .075, y + .075, color=color, lw=2)
    if np.isfinite(v):
        ax.plot(v, y, 'o', color=color, ms=11, mec=PAPER, mew=1.2)


def agreement():
    data = pd.read_csv(OUT / '02_kappa.csv').query("scheme == '4class'").set_index('scope')
    f, ax = plt.subplots(figsize=(8.6, 4.1))
    f.subplots_adjust(left=.19, right=.68, bottom=.16, top=.86)
    ax.set(xlim=(-.025, 1.025), ylim=(-.5, 2.5), xticks=np.arange(0, 1.01, .2), yticks=[])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, 1)))
    ax.grid(axis='x', color=GRID)
    ax.set_title('Cohen’in kappa katsayısı', weight='bold', pad=8, fontsize=16)
    ax.text(1.12, 2.65, 'Tahmin (%95 GA)', size=14, weight='bold')
    for key, y in zip(['overall', 'criminal', 'civil'], [2, 1, 0]):
        r = data.loc[key]
        ax.text(-.075, y, TR[key], ha='right', va='center', weight='bold' if y == 2 else 'normal', size=16)
        interval(ax, y, r.kappa, r.ci_low, r.ci_high, BRANCH.get(key, INK))
        ax.text(1.12, y, f'{num(r.kappa)}  ({num(r.ci_low)}–{num(r.ci_high)})', va='center', size=15,
                color=BRANCH.get(key, INK), weight='bold' if y == 2 else 'normal')
    return f


def accuracy():
    data = pd.read_csv(OUT / '03_pr_table.csv').query("scope == 'cell' and variant == 'strict'") \
        .sort_values(['branch', 'period'], ascending=[False, True])
    f, axs = plt.subplots(1, 2, figsize=(12, 4.85))
    f.subplots_adjust(left=.28, right=.94, top=.84, bottom=.12, wspace=.32)
    for ax, metric, code in zip(axs, ['precision', 'recall'], ['p', 'r']):
        ax.set(xlim=(.5, 1.02), ylim=(-.5, 6.45), xticks=np.arange(.5, 1.01, .1), yticks=[])
        ax.xaxis.set_major_formatter(PCT)
        ax.grid(axis='x', color=GRID)
        ax.set_title(metric.title(), fontsize=19, weight='bold', pad=11)
        for y, r in zip([6, 5, 4, 2.5, 1.5, .5], data.itertuples()):
            col = BRANCH[r.branch]
            if code == 'p':
                ax.text(.45, y, r.period.replace('-', '–'), va='center', ha='right', size=15)
                if y in (6, 2.5):
                    ax.text(.026, y, TR[r.branch], color=col, va='center', weight='bold', size=15)
            v = getattr(r, metric)
            interval(ax, y, v, getattr(r, code + '_boot_lo'), getattr(r, code + '_boot_hi'), col)
            ax.text(1.04, y, pct(v), va='center', weight='bold', color=col, size=14)
    return f


def coverage():
    import g3utils as g3
    frame = g3.load_coverage()
    funnel = pd.read_csv(OUT / '05_chamber_funnel.csv')
    f, axs = plt.subplots(1, 2, figsize=(12, 4.9))
    f.subplots_adjust(left=.074, right=.89, bottom=.11, top=.87, wspace=.15)
    cmap = LinearSegmentedColormap.from_list('coverage', ['#F3E6CA', '#CF9258', '#A24A35', '#5D1024'])
    cmap.set_bad('#D4D2D0')
    for ax, b in zip(axs, BRANCH):
        rows = funnel.loc[funnel.branch.eq(b)]
        codes = sorted(rows.chamber_code, key=lambda s: int(s[:-2]))
        vals = frame.pivot(index='chamber_code', columns='karar_year_clean', values='share') \
            .reindex(index=codes, columns=range(2006, 2026))
        im = ax.imshow(vals.to_numpy(float), vmin=0, vmax=1, cmap=cmap, aspect='auto', interpolation='nearest')
        ticks = [0, 4, 8, 12, 16, 19]
        ax.set_xticks(ticks, [2006 + i for i in ticks], fontsize=12)
        ax.set_yticks(range(0, len(codes), 2), [c[:-2] for c in codes[::2]], fontsize=10)
        ax.set_title(f'{TR[b]}   {pct(rows.k.sum() / rows.n.sum(), 1)}', color=WINE, weight='bold', fontsize=18, pad=10)
    axs[0].set_ylabel('Daire numarası', labelpad=8)
    f.colorbar(im, cax=f.add_axes([.916, .11, .016, .76]), format=PCT,
               ticks=[0, .25, .5, .75, 1]).outline.set_visible(False)
    return f


def rankings():
    data = pd.read_csv(OUT / '07_overlap.csv').query("period == '2006-2025'")
    f, axs = plt.subplots(1, 2, figsize=(12, 4.55))
    f.subplots_adjust(left=.20, right=.966, top=.8, bottom=.18, wspace=.72)
    for ax, k in zip(axs, [50, 10]):
        if k == 50:
            pairs = [('degree', 'pagerank'), ('strength', 'pagerank'), ('degree', 'strength')]
            cats = ['Derece –\nPageRank', 'Güç –\nPageRank', 'Derece –\nGüç']
            title = 'İlk 50’de ortak madde sayısı'
        else:
            pairs = [('article_sum:' + m, 'law_a:' + m) for m in ['degree', 'strength', 'pagerank']]
            cats = ['Derece', 'Güç', 'PageRank']
            title = 'İlk 10’da ortak kanun sayısı'
        ax.set(xlim=(0, k * 1.12), ylim=(-.55, 2.55), xticks=np.linspace(0, k, 6))
        ax.set_yticks([2, 1, 0], cats, fontsize=14)
        ax.tick_params(axis='y', pad=10)
        ax.set_title(title, weight='bold', fontsize=16, pad=20)
        ax.grid(axis='x', color=GRID)
        ax.set_axisbelow(True)
        for b, d in zip(BRANCH, [.16, -.16]):
            vals = []
            for a, c in pairs:
                r = data[(data.branch == b) & (data.a == a) & (data.b == c) & (data.k == k)
                         & (data.level == ('article' if k == 50 else 'law'))]
                assert len(r) == 1
                j = r.jaccard.iloc[0]
                vals.append(round(2 * k * j / (1 + j)))
            bars = ax.barh(np.array([2, 1, 0]) + d, vals, .27, color=BRANCH[b], label=TR[b])
            ax.bar_label(bars, padding=5, fontsize=14, color=BRANCH[b], weight='bold')
    f.legend(*axs[0].get_legend_handles_labels(), loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(.5, -.025))
    return f


def robustness():
    data = pd.read_csv(OUT / '08_robustness.csv').query("level == 'article' and measure == 'pagerank'")
    f, axs = plt.subplots(1, 2, figsize=(12, 4.65))
    f.subplots_adjust(left=.095, right=.978, top=.85, bottom=.22, wspace=.15)
    for ax, b in zip(axs, BRANCH):
        part = data[data.branch == b]
        r = part[part['mode'] == 'shift'].sort_values('rate')
        null = part.loc[part.experiment == 'degree_preserving_null', 'jaccard'].iloc[0]
        x = np.r_[0, r.rate]
        y = np.r_[1, r.jaccard]
        ax.set(xlim=(-.006, .206), ylim=(.435, 1.04), xticks=np.arange(0, .21, .05), yticks=[.5, .6, .7, .8, .9, 1])
        ax.xaxis.set_major_formatter(PCT)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, 1)))
        ax.grid(axis='y', color=GRID)
        ax.fill_between(x, np.r_[1, r.jaccard_lo], np.r_[1, r.jaccard_hi], color=BRANCH[b], alpha=.16)
        ax.plot(x, y, 'o-', color=BRANCH[b], lw=3, ms=7)
        ax.axhline(null, ls='--', color=INK, lw=1.7)
        ax.text(.003, null - .016, f'Dereceyi koruyan null model   {num(null)}', va='top', fontsize=13)
        v = r.loc[np.isclose(r.rate, .1), 'jaccard'].iloc[0]
        ax.text(.1, v - .048, num(v), weight='bold', color=BRANCH[b], ha='center', va='top', fontsize=17)
        ax.set_title(TR[b], weight='bold', color=BRANCH[b], fontsize=19, pad=10)
    axs[0].set_ylabel('Jaccard benzerliği', labelpad=11)
    f.text(.54, .034, 'Rastgele başka maddeye yönlendirilen atıf oranı', ha='center', size=16)
    return f


def errors():
    e = pd.read_csv(OUT / '04_errors.csv').query("table == 'type_by_cell' and branch == 'all'").set_index('level')
    kinds = [('wrong_law', 'Yanlış kanun', WINE), ('not_statute', 'Kanun atfı değil', '#A45A43'),
             ('wrong_article', 'Yanlış madde', '#B47E4A')]
    f, ax = plt.subplots(figsize=(6.6, 3.9))
    f.subplots_adjust(left=.30, right=.93, top=.97, bottom=.05)
    vals = [int(e.loc[k, 'n_error']) for k, _, _ in kinds]
    bars = ax.barh([2, 1, 0], vals, .58, color=[c for *_, c in kinds])
    ax.set_yticks([2, 1, 0], [lab for _, lab, _ in kinds], fontsize=14)
    ax.tick_params(axis='y', pad=8)
    ax.set_xticks([])
    ax.spines['left'].set_visible(True)
    ax.spines['left'].set_color('#B9AA98')
    ax.bar_label(bars, padding=6, fontsize=15, weight='bold')
    ax.set_xlim(0, max(vals) * 1.15)
    return f


def boilerplate():
    groups = ['Eşiği 5’ten 20 karara çıkarmak', 'Kalıp atıfları dahil etmek']
    vals = {'criminal': [47, 11], 'civil': [39, 36]}
    f, ax = plt.subplots(figsize=(12, 4.2))
    f.subplots_adjust(left=.06, right=.98, top=.93, bottom=.2)
    x = np.arange(2)
    for b, d in zip(BRANCH, [-.16, .16]):
        bars = ax.bar(x + d, vals[b], .32, color=BRANCH[b] if b == 'criminal' else '#B47E4A', label=TR[b])
        ax.bar_label(bars, padding=4, fontsize=15, weight='bold')
    ax.set_xticks(x, groups, fontsize=15)
    ax.set_ylim(0, 54)
    ax.set_yticks(range(0, 51, 10))
    ax.grid(axis='y', color=GRID)
    ax.set_axisbelow(True)
    ax.spines['bottom'].set_visible(True)
    ax.spines['bottom'].set_color(GRID)
    f.legend(*ax.get_legend_handles_labels(), loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(.5, -.01),
             handlelength=.8, fontsize=14)
    return f


def donut():
    f, ax = plt.subplots(figsize=(4, 4))
    f.subplots_adjust(0, 0, 1, 1)
    ax.pie([1], colors=[WINE], startangle=90, wedgeprops=dict(width=.22, edgecolor=PAPER, linewidth=2))
    ax.text(0, 0, '%100', ha='center', va='center', fontsize=34, weight='bold', color=WINE)
    ax.set_aspect('equal')
    return f


FIGURES = {'kappa': agreement, 'pr_donem': accuracy, 'kapsam': coverage, 'siralama': rankings,
           'saglamlik': robustness, 'hatalar': errors, 'kalip': boilerplate, 'halka': donut}


if __name__ == '__main__':
    FIG.mkdir(exist_ok=True)
    with plt.rc_context(STYLE):
        for name, fn in FIGURES.items():
            fn().savefig(FIG / f'{name}.png', dpi=220, facecolor=PAPER)
            plt.close('all')
            print('ok', name)
