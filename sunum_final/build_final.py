"""Builds the final deck (29 December) from the saved results in outputs/.

Run:  python sunum_final/build_final.py
Every number that adjudication can change is read from the CSV files, so run it
again after notebooks 01-04 and 08. The checks stop the build if a headline is no
longer true. Needs python-pptx, pandas, matplotlib, pillow and Google Chrome.
"""
import shutil
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
G3 = HERE.parent
sys.path[:0] = [str(G3 / 'src'), str(G3 / 'sunum_tr')]
import progress_figures as pf
import build_slides as bs
from build_slides import Text, Img, Rect, fit, header, foot, rows, W, H
from build_slides import PAPER, INK, WINE, OCHRE, MUTED, DARK, BAND

OUT, FIG = G3 / 'outputs', HERE / 'figures'
NAME = 'Group3_Final_Presentation'
bs.HERE = HERE

# ---------------------------------------------------------------- results
gold = pd.read_csv(OUT / '01_gold_merged.csv')
missed = pd.read_csv(OUT / '01_missed_merged.csv')
pend_ref = int(gold.verdict_final.isna().sum())
pend_miss = int(missed.verdict_final.isna().sum())
n_dis_ref = int((gold.agree == 0).sum())
n_dis_miss = int((missed.found_by != 'both').sum())
PENDING, DIS = pend_ref + pend_miss, n_dis_ref + n_dis_miss
PRELIM = PENDING > 0

kap = pd.read_csv(OUT / '02_kappa.csv').query("scheme == '4class'").set_index('scope')
pr = pd.read_csv(OUT / '03_pr_table.csv')
def cell(branch, variant='strict'):
    d = pr[(pr.variant == variant) & (pr.period == '2006-2025') & (pr.branch == branch)]
    assert len(d) == 1
    return d.iloc[0]
P = {b: cell(b) for b in ('all', 'criminal', 'civil')}
LEN = cell('all', 'lenient')
err = pd.read_csv(OUT / '04_errors.csv').query("table == 'type_by_cell' and branch == 'all' and period == '2006-2025'").set_index('level').n_error.astype(int)
LABEL = {'wrong_law': 'Wrong law', 'not_statute': 'Not a statute', 'wrong_article': 'Wrong article'}
kinds = err[list(LABEL)].sort_values(ascending=False)
cov = pd.read_csv(OUT / '05_coverage_summary.csv').query("period == '2006-2025'").set_index('group')
issues = pd.read_csv(OUT / '06_data_issues.csv')
_e = pd.read_csv(OUT / '04_errors.csv').query("table == 'condition' and branch == 'all' and dimension == 'law_resolved_from'").set_index('level')
GUESS_N, GUESS_X = (int(_e.loc[['context', 'inferred'], c].sum()) for c in ('n', 'n_error'))
OTHER_N, OTHER_X = (int(_e.loc[['number', 'abbreviation'], c].sum()) for c in ('n', 'n_error'))
assert GUESS_X / GUESS_N > 5 * OTHER_X / OTHER_N
rob = pd.read_csv(OUT / '08_robustness.csv').query("level == 'article' and measure == 'pagerank'")
ov = pd.read_csv(OUT / '07_overlap.csv').query("period == '2006-2025'")

def shared(branch, a, b, k, level):
    r = ov[(ov.branch == branch) & (ov.a == a) & (ov.b == b) & (ov.k == k) & (ov.level == level)]
    assert len(r) == 1
    j = r.jaccard.iloc[0]
    return round(2 * k * j / (1 + j))

# Kerem's simulation (notebook 08) with the error rates measured in notebook 03
mea = pd.read_csv(OUT / '08_measured_error.csv').query("variant == 'strict' and level == 'article' and measure == 'pagerank'").set_index(['branch', 'mode'])
base = rob[rob.experiment == 'degree_preserving_null'].set_index('branch').jaccard
B2 = ('criminal', 'civil')
null = {b: round(100 * base[b] / (1 + base[b])) for b in B2}
WRONG = {b: 1 - P[b].precision for b in B2}
MISS = {b: 1 - P[b].recall for b in B2}
KEEP = {b: round(mea.loc[(b, 'both'), 'shared']) for b in B2}
for b in B2:
    ok = abs(mea.loc[(b, 'both'), 'shift_rate'] - WRONG[b]) < 1e-3 and abs(mea.loc[(b, 'both'), 'delete_rate'] - MISS[b]) < 1e-3
    assert ok, 'Notebook 08 used old error rates. Run 08 again after 03.'
BP = {b: shared(b, 'dropped:pagerank', 'kept:pagerank', 50, 'article') for b in null}
LAW = {b: shared(b, 'article_sum:pagerank', 'law_a:pagerank', 10, 'law') for b in null}
SP = {b: shared(b, 'strength', 'pagerank', 50, 'article') for b in null}

# Headlines depend on these. If one fails, rewrite the slide, do not remove the check.
assert P['criminal'].precision > P['civil'].precision
assert P['all'].precision > P['all'].recall
assert KEEP['criminal'] > KEEP['civil']
assert all(KEEP[b] > null[b] and KEEP[b] > BP[b] for b in null)
# Misses that both reviewers reported are not disputed (law-only references count, see notebook 01).
assert not ((missed.found_by == 'both') & (missed.verdict_final == 'rejected')).any(), 'A miss reported by both reviewers was rejected in 01.'
assert kinds.index[0] == 'wrong_law'

_t = pd.read_csv(OUT / '03_tests.csv')
P_BRANCH = float(_t[_t.test.str.startswith('criminal vs civil') & (_t.metric == 'precision')].p_value.iloc[0])
assert P_BRANCH < .05
PTXT = 'p < 0.001' if P_BRANCH < .001 else f'p = {P_BRANCH:.3f}'
p0 = lambda v: f'{v:.0%}'
ci = lambda r, c: f"({getattr(r, c + '_boot_lo'):.0%}–{getattr(r, c + '_boot_hi'):.0%})".replace('%–', '–')
STATUS = f'Preliminary: {PENDING} of {DIS} disagreements are still open.' if PRELIM else f'A third reviewer resolved all {DIS} disagreements.'
TAG = 'Preliminary results' if PRELIM else 'Final results'

# ---------------------------------------------------------------- figures
def errors():
    f, ax = plt.subplots(figsize=(6.6, 3.9))
    f.subplots_adjust(left=.30, right=.93, top=.97, bottom=.05)
    y = [2, 1, 0]
    bars = ax.barh(y, kinds.values, .58, color=[WINE, '#A45A43', '#B47E4A'])
    ax.set_yticks(y, [LABEL[k] for k in kinds.index], fontsize=14)
    ax.tick_params(axis='y', pad=8); ax.set_xticks([])
    ax.spines['left'].set_visible(True); ax.spines['left'].set_color('#B9AA98')
    ax.bar_label(bars, padding=6, fontsize=15, weight='bold')
    ax.set_xlim(0, kinds.max() * 1.15)
    return f

def boilerplate():
    f, ax = plt.subplots(figsize=(12, 4.2))
    f.subplots_adjust(left=.06, right=.98, top=.92, bottom=.2)
    th = ov[(ov.comparison.str.contains('thresh')) & (ov.level == 'article') & (ov.k == 50) & ov.a.str.contains('pagerank')] if 'comparison' in ov else ov[:0]
    base = {}
    for b in null:
        t = th[(th.branch == b) & th.a.str.contains('5') & th.b.str.contains('20')]
        assert len(t) == 1, t[['a', 'b']].to_string()
        j = t.jaccard.iloc[0]
        base[b] = round(100 * j / (1 + j))
    x = np.arange(2)
    for b, d in zip(null, [-.16, .16]):
        bars = ax.bar(x + d, [base[b], BP[b]], .32, color=pf.BRANCH[b], label=b.title())
        ax.bar_label(bars, padding=4, fontsize=16, weight='bold')
    ax.set_xticks(x, ['Raise the cutoff from 5 to 20 decisions', 'Include boilerplate articles'], fontsize=15)
    ax.set_ylim(0, 54); ax.set_yticks(range(0, 51, 10)); ax.grid(axis='y', color=pf.GRID); ax.set_axisbelow(True)
    f.legend(*ax.get_legend_handles_labels(), loc='lower center', ncol=2, frameon=False, bbox_to_anchor=(.5, -.01), handlelength=.8, fontsize=14)
    boilerplate.base = base
    return f

def figures():
    shutil.copyfile(OUT / '08_fig_measured_error.png', FIG / 'measured_error.png')
    todo = {'kappa': lambda: pf.agreement(OUT), 'period': lambda: pf.accuracy(OUT), 'coverage': lambda: pf.coverage(OUT),
            'rankings': lambda: pf.rankings(OUT), 'errors': errors, 'boilerplate': boilerplate}
    with plt.rc_context(pf.STYLE):
        for n, fn in todo.items():
            fn().savefig(FIG / f'{n}.png', dpi=220, facecolor=PAPER)
            plt.close('all')

# ---------------------------------------------------------------- slides
def table():
    cols = [(.75, 2.2, 'Cases', 'left'), (2.95, 1.95, 'Citations', 'right'), (4.9, 4.0, 'Precision (95% CI)', 'right'), (8.9, 3.67, 'Recall (95% CI)', 'right')]
    data = [(n, str(int(P[k].n_refs)), f"{p0(P[k].precision)}  {ci(P[k], 'p')}", f"{p0(P[k].recall)}  {ci(P[k], 'r')}") for n, k in (('Criminal', 'criminal'), ('Civil', 'civil'), ('Overall', 'all'))]
    top, rh = 2.33, .92
    els = [Rect(.75, top, 11.82, .72, WINE), Rect(.75, top + .72 + 2 * rh, 11.82, rh, BAND)]
    for x, w, lab, al in cols:
        els.append(Text(x + .2, top, w - .4, .72, lab, 15.5, PAPER, bold=al == 'left', align=al, valign='middle'))
    for r, vals in enumerate(data):
        for (x, w, _, al), v in zip(cols, vals):
            els.append(Text(x + .2, top + .72 + r * rh, w - .4, rh, v, 18, WINE if r == 2 else INK, bold=r == 2 or al == 'left', align=al, valign='middle'))
    return els

def before_review(branch=None):
    """Strict results from the first two labels only, as in the progress presentation."""
    g, m = (d if branch is None else d[d.branch == branch] for d in (gold, missed))
    v = g.verdict_strict
    tp, fp = int((v == 'correct').sum()), int((v != 'correct').sum())
    return dict(TP=tp, FP=fp, missed=len(m), precision=tp / (tp + fp), recall=tp / (tp + len(m) + int(v.isin(['wrong_law', 'wrong_article']).sum())))

OLD = {b: before_review(None if b == 'all' else b) for b in P}
_d, _s = gold[(gold.agree == 0) & gold.verdict_final.notna()], missed[(missed.found_by != 'both') & missed.verdict_final.notna()]
FIXED, CONFIRMED, REJECTED = int((_d.verdict_final == 'correct').sum()), int((_s.verdict_final == 'confirmed').sum()), int((_s.verdict_final == 'rejected').sum())
if not PRELIM:
    assert OLD['all']['FP'] - FIXED == int(kinds.sum()) and OLD['all']['missed'] - REJECTED == err['missed']

def compare_table():
    cols = [(.75, 4.6, 'Criminal and civil', 'left'), (5.35, 3.6, 'Progress talk', 'right'), (8.95, 3.62, 'After third review' if not PRELIM else 'Now', 'right')]
    o, a = OLD['all'], P['all']
    data = [('Precision', f"{o['precision']:.1%}", f'{a.precision:.1%}'), ('Recall', f"{o['recall']:.1%}", f'{a.recall:.1%}'),
            ('Wrong citations', str(o['FP']), str(int(kinds.sum()))), ('Missing citations', str(o['missed']), str(err['missed']))]
    top, rh = 2.05, .74
    els = [Rect(.75, top, 11.82, .62, WINE)] + [Text(x + .2, top, w - .4, .62, l, 15.5, PAPER, bold=al == 'left', align=al, valign='middle') for x, w, l, al in cols]
    for i, vals in enumerate(data):
        for (x, w, _, al), v, c in zip(cols, vals, (INK, MUTED, WINE)):
            els.append(Text(x + .2, top + .62 + i * rh, w - .4, rh, v, 19, c, bold=c != MUTED, align=al, valign='middle'))
    return els

def build():
    S, N = [], []
    def add(who, sec, speech, *els):
        S.append([e for g in els for e in (g if isinstance(g, list) else [g])]); N.append((who, sec, ' '.join(speech.split())))

    add('Safa', 15, """Hello everyone. We are Group 3. Our question is simple. Can we trust the links between Yargıtay
        decisions and statute articles, and do errors change the rankings?""",
        Rect(0, 0, 7.8, H, DARK), Text(.75, .72, 6.8, .4, 'CSE4081     Group 3     Final presentation', 15.5, PAPER),
        Text(.75, 1.75, 6.9, 2.6, 'How reliable is\nYargıtay’s citation\nnetwork?', 44, PAPER, bold=True),
        Text(.75, 4.9, 6.9, .4, 'Statute citations in Turkish Court of Cassation decisions', 16, PAPER),
        Text(.75, 5.65, 6.9, .7, 'Safa Bakırcıoğlu, Umut Çağlar Çelik, Kutluay Talay,\nErol Kahyaoğlu and Kerem Adalı', 14.5, PAPER),
        Text(.75, 6.6, 6.9, .4, '29 December 2026', 15, PAPER, italic=True), fit(FIG / 'terazi.png', 8.1, .8, 5.0, 5.7))

    add('Safa', 35, """In our network, a link means that a decision cites an article. Here the system found the right article
        number, 364, but the wrong law. Both reviewers corrected it to Law 2004. One small error creates a false link.
        So we checked how often this happens. Çağlar will explain how.""",
        header('One wrong law number creates a false link', 'A civil decision from 2020 cites Article 364'),
        Text(.75, 2.4, 6.5, .4, 'System output', 16, MUTED), Text(.75, 2.85, 6.8, .7, 'Law 5311, Article 364', 30, INK, bold=True),
        Text(.75, 3.95, 6.5, .4, 'Both reviewers’ correction', 16, MUTED), Text(.75, 4.4, 6.8, .7, 'Law 2004, Article 364', 30, WINE, bold=True),
        fit(FIG / 'ag.png', 7.25, 1.75, 5.6, 5.1))

    third = (f'The reviewers disagreed on {n_dis_ref} labels and {n_dis_miss} possible misses. ' + (f'{DIS - PENDING} of {DIS} are resolved.' if PRELIM else f'All {DIS} are resolved.'))
    add('Çağlar', 45, f"""We used 300 decisions. Half are criminal and half are civil, with 50 from each branch in each of three
        periods. Two reviewers checked every decision. They labelled {len(gold)} citations and also listed citations that the
        system missed. They disagreed in {DIS} places. A third group member, who had not labelled that decision before, made the final choice. Some labels and third reviews used AI suggestions. {f'We still have {PENDING} open cases, so some results are preliminary.' if PRELIM else ''}""",
        header('We checked 300 decisions in three steps', '150 criminal and 150 civil decisions, 50 per branch in each period, 2006–2025'),
        rows([('01', 'Two reviews', f'23 students gave two labels to each of the {len(gold)} citations.'),
              ('02', 'Agreement', 'We measured agreement before we changed any label.'),
              ('03', 'Third reviewer', third)]),
        foot('01_merge_annotations.ipynb  ·  Some labels and third reviews used AI suggestions.'))

    k = kap.loc['overall']; agree = int((gold.agree == 1).sum())
    add('Çağlar', 60, f"""The reviewers gave the same label to {agree} of {len(gold)} citations. That is {k.percent_agreement:.0%}. But most labels
        were "correct", so we would expect {k.expected_agreement:.0%} by chance. Cohen's kappa removes this chance part. Overall kappa is
        {k.kappa:.2f}. It is lower for criminal cases, {kap.loc['criminal'].kappa:.2f}, with a wide interval, because errors there are rare. For civil cases it
        is {kap.loc['civil'].kappa:.2f}. We calculated this before the third review. Kutluay will show the accuracy results.""",
        header(f'Reviewers agreed on {agree} of {len(gold)} citations', f'Citations in {int(k.n_decisions)} criminal and civil decisions, 2006–2025'),
        fit(FIG / 'kappa.png', .55, 2.1, 8.6, 4.1),
        Text(9.55, 2.35, 3.4, .9, p0(k.percent_agreement), 44, WINE, bold=True), Text(9.55, 3.3, 3.4, .4, 'Observed agreement', 17, INK),
        Text(9.55, 4.2, 3.4, .9, p0(k.expected_agreement), 44, MUTED, bold=True), Text(9.55, 5.15, 3.4, .4, 'Expected by chance', 17, INK),
        foot('02_kappa.ipynb  ·  Four labels, before the third review. The system found no citations in the other 30 decisions.'))

    a = P['all']
    add('Kutluay', 55, f"""Precision asks how many of the found citations are right. Recall asks how many of the real citations the system
        found. Under strict scoring, precision is {p0(a.precision)} and recall is {p0(a.recall)}. Precision is higher in criminal cases, {p0(P['criminal'].precision)}
        against {p0(P['civil'].precision)}, and this difference is significant. Strict scoring also counts a wrong link as a missed one. With lenient scoring, recall is {p0(LEN.recall)}.
        {'These numbers may change when the last disagreements are resolved.' if PRELIM else ''}""",
        header('Most links are correct, but some are missing', f'{TAG}, strict scoring, 300 decisions, 2006–2025'), table(),
        Text(.75, 6.05, 11.8, .45, f'Strict scoring also counts a wrong link as a missed one. With lenient scoring, recall is {p0(LEN.recall)}.', 17, MUTED, italic=True),
        foot(f'03_precision_recall.ipynb  ·  Decision-level bootstrap, 1,000 samples. Criminal vs civil precision: Fisher test (lenient), {PTXT}. {STATUS}'))

    cells = pr[(pr.scope == 'cell') & (pr.variant == 'strict')]
    rc, rv = (cells[cells.branch == b].recall for b in ('criminal', 'civil'))
    add('Kutluay', 25, f"""We also split the results by period. Criminal recall stays between {p0(rc.min())} and {p0(rc.max())}. Civil recall is between {p0(rv.min())} and
        {p0(rv.max())}. The intervals overlap, so we do not claim a change over time.""",
        header('We see no clear change over time', 'Strict scoring with 95% bootstrap confidence intervals'), fit(FIG / 'period.png', .45, 1.95, 12.4, 4.8),
        foot(f'03_precision_recall.ipynb  ·  50 decisions in each group. The sample has no decisions from 2025. {STATUS if PRELIM else ""}'))

    tot = int(kinds.sum())
    both = int((missed.found_by == 'both').sum())
    mtxt = f'missing citations\n({pend_miss} still under review)' if PRELIM else 'missing citations after\nthe third review'
    add('Kutluay', 45, f"""We found {tot} wrong citations. In {err['wrong_law']} of them the law was wrong. In {err['not_statute']} the text was not a statute reference.
        Only {err['wrong_article']} had the wrong article. The risk is highest when the law number is not written next to the article. Then {GUESS_X} of {GUESS_N} links were wrong. But missing citations are the bigger problem. We counted {err['missed']}. {both} of them were reported
        by both reviewers. Erol will now look at the full data set.""",
        header('The system misses more than it gets wrong' if err['missed'] > tot else 'Wrong laws are the most common error', f'Strict scoring, {len(gold)} criminal and civil citations, 2006–2025'),
        fit(FIG / 'errors.png', .55, 2.1, 7.4, 3.8), Text(8.85, 2.75, 4.0, 1.1, str(err['missed']), 54, WINE, bold=True),
        Text(8.85, 4.1, 4.1, .9, mtxt, 18, INK), Text(8.85, 5.4, 4.1, .4, f'Both reviewers reported {both}.', 15, MUTED, italic=True),
        Text(.75, 6.3, 12, .4, f'When the system took the law from context, {GUESS_X} of {GUESS_N} links were wrong. Otherwise {OTHER_X} of {OTHER_N}.', 16, WINE, bold=True),
        foot(f'04_error_classes.ipynb  ·  {STATUS}'))

    cr, cv = cov.loc['criminal'], cov.loc['civil']
    add('Erol', 60, f"""Now we leave the sample and look at all decisions. Each row is a chamber and each column is a year. Dark cells mean
        that most decisions have a statute reference. The share is {cr.share_refs:.1%} for criminal cases and {cv.share_refs:.1%} for civil cases. If all chambers
        were the same, we would not see such large differences. Cramér's V is 0.37 for criminal and 0.63 for civil chambers. But a
        low share is not always an error. Some decisions are short and cite no law.""",
        header('Coverage depends on the chamber', 'Share of decisions with a statute reference, 2006–2025. Gray marks missing data.'),
        fit(FIG / 'coverage.png', .65, 1.85, 12.2, 4.75),
        Text(.75, 6.42, 12, .38, 'Chamber effect (Cramér’s V): 0.37 in criminal cases, 0.63 in civil cases', 16, WINE, bold=True),
        Text(.75, 6.9, 10.6, .3, f'05_coverage.ipynb  ·  {int(cr.n_decisions):,} criminal and {int(cv.n_decisions):,} civil decisions, without general assemblies. Baseline: same share in every chamber.', 9, MUTED, italic=True))

    add('Erol', 45, f"""We also listed {len(issues)} data problems for our instructor. Three are serious. First, criminal coverage falls from 62 percent in
        2024 to 1.8 percent in 2025. We do not know the cause, so please be careful with 2025. Second, 675 references have an impossible law
        number, often a paragraph number. Third, 167 decisions have a year that conflicts with their own case number. Kerem will show what errors do to the rankings.""",
        header(f'We found {len(issues)} data problems', 'Three of them can affect network or time analysis'),
        rows([('62% → 1.8%', '', 'Criminal coverage fell between 2024 and 2025. The cause is not confirmed.'),
              ('675', '', 'References have a law number with only one or two digits, such as “Law 53”.'),
              ('167', '', 'Decisions have a year that conflicts with their case number.')]),
        foot('06_data_issues.ipynb  ·  Full list: docs/06_data_issues.md'))

    add('Kerem', 35, f"""We ranked articles with degree, strength and PageRank. In criminal cases, strength and PageRank share {SP['criminal']} of the top 50
        articles. In civil cases they share {SP['civil']}. We also ranked whole laws in two ways. The two lists share {LAW['criminal']} of the top ten criminal laws and {LAW['civil']} of the
        top ten civil laws. So the choice of measure matters more in civil cases.""",
        header('The top laws stay similar at both levels', 'We ranked laws directly and by total article score, 2006–2025'), fit(FIG / 'rankings.png', .6, 2.0, 12.2, 4.65),
        foot('07_top50_article_vs_law.ipynb  ·  Baseline: two random top 50 lists share about 5 criminal or 7 civil articles.'))

    add('Kerem', 35, f"""Some articles appear in almost every decision as standard text. We call them boilerplate and remove 55 of them. This choice is
        important. If we keep them, only {BP['criminal']} of the top 50 criminal articles stay the same. In civil cases {BP['civil']} stay. Changing the minimum number of
        decisions has a smaller effect.""",
        header('Boilerplate changes the criminal top 50', 'Articles that stay in the PageRank top 50, 2006–2025'), fit(FIG / 'boilerplate.png', .6, 2.1, 12.2, 4.4),
        foot('07_top50_article_vs_law.ipynb  ·  The main analysis removes 55 boilerplate articles and needs at least 10 decisions per article.'))

    add('Kerem', 60, f"""On 18 December we used a test rate of ten percent. Now we use the error rates that we measured. We deleted links at the
        rate the system misses them. We moved links to random articles at the rate it gets them wrong. We repeated this 100 times. For criminal cases, about
        {KEEP['criminal']} of the top 50 articles stay. For civil cases, about {KEEP['civil']} stay. The dashed lines show our null model. It shuffles the links but keeps the
        number of links per node, and it shares only {null['criminal']} criminal and {null['civil']} civil articles. So the criminal ranking is stable. The civil ranking is more
        fragile. Real errors may not be random, so the true effect could be larger.""",
        header('Errors change civil rankings more', 'PageRank top 50 with our measured error rates, 2006–2025'), fit(FIG / 'measured_error.png', .5, 1.85, 12.3, 4.85),
        foot(f'08_top50_robustness.ipynb  ·  Strict rates count a wrong link twice, so this is a pessimistic test.{" Preliminary." if PRELIM else ""}'))

    add('Kerem', 20, """All results come from eight notebooks. Run them in order with seed 2026 and you get the same numbers. We did not edit
        the source data by hand. Safa will close with our answer.""",
        header('Eight notebooks reproduce every result', 'Run 01 to 08 in order with the fixed random seed 2026'),
        rows([('01–04', 'Review quality', 'Merge the reviews, measure agreement, precision and recall, and classify errors.'),
              ('05–06', 'Coverage', 'Compare chambers and years. Check dates and law numbers.'),
              ('07–08', 'Rankings', 'Compare top 50 lists. Run 100 simulations per error rate and a null model.')]),
        foot('Criminal and civil networks are separate. We used karar_year_clean.'))

    add('Safa', 40, f"""So, how reliable is the network? The links that exist are mostly right. Precision is {p0(a.precision)}. But the system misses or mislinks about {MISS_ALL:.0%} of the real
        citations. Criminal rankings can be used with confidence if boilerplate is removed. Civil rankings, especially lower positions,
        need more care. And 2025 needs a check before any time analysis.""",
        header('Our answer: reliable links, but not complete', f'{TAG} for criminal and civil cases, 2006–2025'),
        Text(.75, 2.2, 7.5, 1.6, f'{p0(a.precision)} precision\n{p0(a.recall)} recall', 40, WINE, bold=True),
        Text(.75, 4.25, 7.7, .5, 'Criminal rankings are stable, civil rankings are more fragile.', 18, INK),
        Text(.75, 4.85, 7.7, .5, f'After errors, {KEEP["criminal"]} criminal and {KEEP["civil"]} civil top 50 articles stay.', 18, INK),
        Text(.75, 5.45, 7.7, .5, 'Remove boilerplate, and check the 2025 data first.', 18, INK),
        fit(FIG / 'kitaplar.png', 8.75, 2.75, 3.9, 2.6),
        foot(f'Strict scoring. {STATUS} Reviewers may also miss citations, so true recall may be lower.'))

    add('Safa', 5, 'Thank you for listening. We are happy to take your questions.', Rect(0, 0, W, H, DARK),
        Text(0, 2.95, W, 1.3, 'Thank you', 60, PAPER, bold=True, align='center', valign='middle'))

    # Backup slide after the closing slide. It has no speaker and no time.
    S.append(header('The third review changed few results', f'Strict scoring, 300 decisions, {len(gold)} citations, 2006–2025') + compare_table()
             + [Text(.75, 5.95, 11.8, .45, f'{FIXED} of {n_dis_ref} disputed labels became correct. {CONFIRMED} of {n_dis_miss} possible misses were confirmed.', 17, INK)]
             + foot(f"Backup slide  ·  01_merge_annotations.ipynb, 03_precision_recall.ipynb  ·  Kappa stays {kap.loc['overall'].kappa:.2f} because it uses the first two labels. {STATUS}"))

    for i, s in enumerate(S, 1):
        full = isinstance(s[0], Rect) and s[0].w == W
        s.append(Text(11.6, 7.05, 1.45, .3, f'{i} / {len(N)}' if i <= len(N) else 'Backup', 10, PAPER if full else WINE, align='right'))
    return S, N

MISS_ALL = 1 - P['all'].recall

def data_rows_fix(slides):
    """The data problem slide has long numbers: give them the space of the empty middle column."""
    for s in slides:
        if any(isinstance(e, Text) and e.text == '62% → 1.8%' for e in s):
            for e in s:
                if isinstance(e, Text) and e.size == 28:
                    e.w, e.size = 4.7, 34
            s[:] = [e for e in s if not (isinstance(e, Text) and e.text == '')]

def notes(path, N):
    from pptx import Presentation
    prs = Presentation(path)
    for sl, (who, sec, sp) in zip(prs.slides, N):
        sl.notes_slide.notes_text_frame.text = f'{who} · {sec} sec\n\n{sp}'
    prs.core_properties.title, prs.core_properties.author = 'How reliable is Yargıtay’s citation network?', 'CSE4081 Group 3'
    prs.save(path)

def speech(N):
    L = ['# Group 3 final presentation: speech', '', '> `sunum_final/build_final.py` writes this file. Do not edit it by hand.', '', f'**Status:** {STATUS}', '', '| Speaker | Slides | Time |', '|---|---|---|']
    i = 0
    while i < len(N):
        j = i
        while j + 1 < len(N) and N[j + 1][0] == N[i][0]: j += 1
        t = sum(n[1] for n in N[i:j + 1]); L.append(f'| {N[i][0]} | {i + 1}–{j + 1} | {t // 60}:{t % 60:02d} |'); i = j + 1
    t = sum(n[1] for n in N); L += [f'| **Total** | | **{t // 60}:{t % 60:02d}** |', '']
    for i, (who, sec, sp) in enumerate(N, 1): L += [f'## {i}. {who} · {sec} sec', '', sp, '']
    (HERE / 'speech_EN.md').write_text('\n'.join(L), encoding='utf-8')

PERSON = {'Safa': 'Safa Bakırcıoğlu', 'Çağlar': 'Umut Çağlar Çelik', 'Kutluay': 'Kutluay Talay', 'Erol': 'Erol Kahyaoğlu', 'Kerem': 'Kerem Adalı'}

def guide_tr():
    """One entry per slide, in slide order: title, meaning, what to say, (question, answer) pairs."""
    y = lambda v, d=0: ('%' + f'{v * 100:.{d}f}').replace('.', ',')
    n = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')
    a, c, h, k = P['all'], P['criminal'], P['civil'], kap.loc['overall']
    cells = pr[(pr.scope == 'cell') & (pr.variant == 'strict')]
    rc, rv = (cells[cells.branch == b].recall for b in B2)
    pc_ = cells[cells.branch == 'criminal'].set_index('period').precision
    P_CRIM_T = pd.read_csv(OUT / '03_tests.csv').query("test == 'criminal: 2006-2010 vs 2017-2025' and metric == 'precision'").p_value.iloc[0]
    assert P_CRIM_T > .05, 'Slide 6 says that there is no clear change. Check it again.'
    agree, tot, both = int((gold.agree == 1).sum()), int(kinds.sum()), int((missed.found_by == 'both').sum())
    cr, cv = cov.loc['criminal'], cov.loc['civil']
    durum = f'{DIS} anlaşmazlığın {DIS - PENDING} tanesi çözüldü, {PENDING} tanesi bekliyor. Bu yüzden sayılar ön sonuç.' if PRELIM else f'{DIS} anlaşmazlığın hepsi çözüldü.'
    return [
        ('Açılış', 'Araştırma sorumuzu söylüyor: Yargıtay kararları ile kanun maddeleri arasındaki bağlantılara güvenebilir miyiz?',
         ['Selam ver, grubu tanıt.', 'Soruyu tek cümleyle söyle: bağlantılar ne kadar doğru ve hatalar sıralamayı değiştiriyor mu?'], []),
        ('Tek bir yanlış kanun numarası', 'Gerçek bir hata örneği. Sistem madde numarasını (364) doğru bulmuş ama kanunu yanlış yazmış: 5311 yerine 2004 olmalı. Ağda olmayan bir bağlantı oluşuyor.',
         ['Ağı açıkla: karar bir maddeye atıf yapıyorsa aralarında bağlantı var.', 'Önce 5311’i, sonra 2004’ü göster.', '“Bunun ne sıklıkta olduğunu ölçtük” diyerek sözü Çağlar’a ver.'],
         [('Kanun numarası neden önemli?', 'Aynı madde numarası birçok kanunda var. 5311:364 ile 2004:364 ağda iki ayrı düğüm.')]),
        ('300 kararı üç adımda kontrol ettik', f'Yöntemi anlatıyor. İki dal × üç dönem × 50 karar = 300 karar. Her karara iki kişi baktı, anlaşamadıkları yerde üçüncü kişi karar verdi. {durum}',
         [f'300 karar, {len(gold)} atıf, karar başına iki kişi.', f'Anlaşmazlık: {n_dis_ref} etiket ve {n_dis_miss} olası eksik atıf.', 'Üçüncü kişi o kararı daha önce etiketlememiş biri.', 'Yapay zeka önerisi kullanıldığını açıkça söyle.'],
         [('Yapay zeka kullandınız mı?', 'Evet, bazı etiketlerde ve üçüncü incelemelerde yapay zeka önerisi kullandık. Bu yüzden kappayı tamamen bağımsız iki insanın uyumu diye sunmuyoruz.'),
          ('Neden 300 karar?', 'Örneklemi hocamız verdi: her dal ve dönemden 50 karar.')]),
        ('Değerlendiriciler ne kadar anlaştı?', f'{len(gold)} atıfın {agree} tanesinde aynı etiket verilmiş ({y(k.percent_agreement)}). Çoğu etiket “doğru” olduğu için şansla da {y(k.expected_agreement)} uyum beklenir. Kappa bu şans payını çıkarır: {n(k.kappa)}.',
         [f'Önce {y(k.percent_agreement)} ve {y(k.expected_agreement)} sayılarını göster.', f'Genel kappa {n(k.kappa)}, ceza {n(kap.loc["criminal"].kappa)}, hukuk {n(kap.loc["civil"].kappa)}.', 'Kappayı üçüncü incelemeden önce hesapladığımızı söyle.', 'Sözü Kutluay’a ver.'],
         [(f'Uyum {y(k.percent_agreement)} iken ceza kappası neden {n(kap.loc["criminal"].kappa)}?', 'Cezada hata az, neredeyse her etiket “doğru”. Şansla beklenen uyum yükselince kappa düşer. Güven aralığı da geniş.'),
          ('Neden 270 karar?', 'Diğer 30 kararda sistem hiç atıf bulmadı. Karşılaştıracak etiket yok, ama eksik atıf kontrolünde kullandık.')]),
        ('Precision ve recall', f'Precision: sistemin bulduklarının kaçı doğru? {y(a.precision)}. Recall: gerçek atıfların kaçını buldu? {y(a.recall)}. Parantezler %95 güven aralığı.',
         ['İki kavramı birer cümleyle açıkla.', f'Alt satırı göster: {y(a.precision)} ve {y(a.recall)}.', f'Ceza {y(c.precision)}, hukuk {y(h.precision)} precision. Fark anlamlı ({PTXT.replace('.', ',')}).', f'Lenient puanlamada recall {y(LEN.recall)}.'],
         [('Recall’u nasıl hesapladınız?', f'Doğru bulunan {int(a.TP)}, kaçırılan veya yanlış bağlanan {int(a.FN)}. {int(a.TP)} / {int(a.TP + a.FN)} = {y(a.recall)}.'),
          ('Strict ve lenient farkı ne?', 'Strict, yanlış bağlanan atıfı hem yanlış hem de eksik sayar. Lenient yalnızca yanlış sayar.')]),
        ('Zamanla değişti mi?', 'Aynı sonuçlar dal ve dönem kırılımında. Çizgiler güven aralığı. Aralıklar üst üste biniyor, yani zamanla belirgin bir değişim iddia edemeyiz.',
         [f'Ceza recall {y(rc.min())}–{y(rc.max())}, hukuk {y(rv.min())}–{y(rv.max())} arasında.', 'Hukukta son dönemi göster, “fark var gibi ama kanıt yetmiyor” de.'],
         [('Hukukta sistem kötüleşti mi?', 'Bunu söyleyemeyiz. O grupta yalnızca 50 karar var, aralıklar örtüşüyor.'),
          (f'Cezada precision {y(pc_["2006-2010"])} iken {y(pc_["2017-2025"])} olmuş, bu düşüş değil mi?', f'Bir düşüş eğilimi var ama sınırda kalıyor (Fisher p = {n(P_CRIM_T, 3)}, eşik 0,05). Bu yüzden kesin bir değişim demiyoruz.')]),
        ('Hata türleri', f'{tot} yanlış atıf var: {err["wrong_law"]} yanlış kanun, {err["not_statute"]} kanun atfı değil, {err["wrong_article"]} yanlış madde. Kaçırılan atıf ise {err["missed"]}. Asıl sorun kaçırılanlar.',
         ['Çubukları, sonra sağdaki büyük sayıyı göster.', f'Önemli bulgu: kanun numarası maddenin yanında yazmıyorsa sistem bağlamdan tahmin ediyor ve {GUESS_N} atıfın {GUESS_X} tanesi yanlış çıkıyor. Diğerlerinde {OTHER_N} atıfın {OTHER_X} tanesi.', 'Sözü Erol’a ver.'],
         [('Bütün eksik atıflar kesin mi?', f'{both} tanesini iki kişi de buldu. Yalnız bir kişinin bulduğu {n_dis_miss} tanesine üçüncü kişi baktı' + (f', {pend_miss} tanesi bekliyor.' if PRELIM else '.')),
          ('Bu sorun nasıl düzelir?', 'Kanun numarası metinde açık değilse atıf işaretlenmeli veya ağdan çıkarılıp sonuç yeniden bakılmalı.')]),
        ('Kapsam daireye göre değişiyor', f'Artık örneklem değil, bütün kararlar. Her satır bir daire, her sütun bir yıl. Koyu renk, kararların çoğunda kanun atfı var demek. Ceza {y(cr.share_refs, 1)}, hukuk {y(cv.share_refs, 1)}.',
         ['Satır, sütun ve rengi açıkla.', 'Üstteki iki yüzdeyi göster.', 'Daire farkı büyük: Cramér V cezada 0,37, hukukta 0,63.', 'Düşük oran her zaman hata değildir, bazı kararlar kısa usul kararı.'],
         [('Düşük kapsam düşük recall mı demek?', 'Hayır. Kapsam, atıf içeren kararların oranı. Recall, gerçek atıfların kaçının bulunduğu.'),
          ('Karşılaştırma neye göre?', 'Baseline: bütün dairelerde oran aynı olsaydı. Ki-kare testi bunu iki dalda da reddediyor (p < 0,001).')]),
        (f'{len(issues)} veri sorunu', 'Hocaya bildirilecek sorunların en önemli üçü: 2025’te atıf oranının çökmesi, imkânsız kanun numaraları, çelişkili yıllar.',
         ['%62’den %1,8’e düşüşü göster, nedenini bilmediğimizi söyle.', '675 atıfta kanun numarası bir veya iki haneli. Bunlar kanun değil, örneğin fıkra numarası veya para tutarı.', '167 kararda yıl, karar numarasıyla çelişiyor.', 'Sözü Kerem’e ver.'],
         [('2025 neden düştü?', 'Bilmiyoruz. Örneklemde 2025 kararı yok. Metin biçimi değişmiş olabilir, kontrol edilmeli.')]),
        ('Sıralamalar', f'Solda: farklı ölçülerle yapılan ilk 50 madde listelerinin kaçı ortak. Sağda: kanunları iki yolla sıralayınca ilk 10’un kaçı ortak. PageRank’te ceza {LAW["criminal"]}/10, hukuk {LAW["civil"]}/10.',
         ['Degree: kaç farklı maddeyle birlikte geçiyor. Strength: ne sıklıkta birlikte geçiyor. PageRank: komşuların önemi de hesaba katılıyor.', f'Strength ile PageRank cezada {SP["criminal"]}, hukukta {SP["civil"]} ortak madde veriyor.', 'Sonuç: ölçü seçimi hukukta daha çok fark yaratıyor.'],
         [('Rastgele olsaydı kaç ortak olurdu?', 'Yaklaşık 5 ceza veya 7 hukuk maddesi.')]),
        ('Kalıp maddelerin etkisi', f'Neredeyse her kararda geçen 55 kalıp maddeyi çıkarıyoruz. Çıkarmasaydık cezada ilk 50’nin yalnızca {BP["criminal"]}, hukukta {BP["civil"]} tanesi aynı kalırdı.',
         ['“Boilerplate” kelimesini açıkla: her kararda tekrar eden standart ifade.', f'Cezadaki {BP["criminal"]} çubuğunu göster.', 'Bu seçim, en az karar eşiğinden çok daha etkili.'],
         [('Neden 55 madde?', 'Veri setinde aday kalıp madde olarak işaretli gelen maddeler. Bütün gruplar aynı kuralı kullanıyor.')]),
        ('Hatalar sıralamayı değiştiriyor mu?', f'Örneklemde ölçtüğümüz hata oranlarını ağa uyguladık: kaçırma oranı kadar bağlantı sildik, yanlış oranı kadarını rastgele taşıdık, 100 kez tekrarladık. İlk 50’de cezada {KEEP["criminal"]}, hukukta {KEEP["civil"]} madde kalıyor.',
         ['18 Aralık’ta %10 varsaymıştık, şimdi ölçülen oranları kullandığımızı söyle.', '“Both” satırlarını göster.', f'Null model cezada {null["criminal"]}, hukukta {null["civil"]}. Bizim sonuçlar bunun üstünde.', 'Sonuç: ceza sıralaması sağlam, hukuk daha kırılgan.'],
         [('Null model neyi koruyor?', 'Her kararın ve her maddenin bağlantı sayısını koruyor, kimin kime bağlı olduğunu karıştırıyor.'),
          ('En önemli sınır ne?', 'Hataları rastgele dağıttık. Gerçekte hep aynı kanunlar karışıyorsa etki daha büyük olabilir.')]),
        ('Sonuçlar tekrar üretilebilir', 'Bütün sayılar sekiz notebook’tan geliyor. Sabit seed (2026) ile sırayla çalıştırınca aynı sonuç çıkıyor.',
         ['Üç grubu birer cümleyle geç.', 'Veriyi elle değiştirmediğimizi söyle.', 'Sözü Safa’ya ver.'],
         [('Güven aralıkları nasıl hesaplandı?', '1.000 bootstrap örneği, karar bazında. Aynı karardaki atıflar birlikte kalıyor.')]),
        ('Cevabımız', f'Araştırma sorusunun cevabı: var olan bağlantılar çoğunlukla doğru ({y(a.precision)}), ama gerçek atıfların yaklaşık {y(MISS_ALL)} kadarı eksik veya yanlış yere bağlı. {durum}',
         [f'{y(a.precision)} precision, {y(a.recall)} recall.', 'Ceza sıralaması güvenle kullanılabilir, kalıp maddeler çıkarılmışsa.', 'Hukuk sıralamasında, özellikle alt sıralarda dikkat.', '2025 verisi kontrol edilmeden zaman analizi yapılmamalı.'],
         [('Diğer gruplara öneriniz ne?', 'Kalıp maddeleri çıkarın, 2025’i ayrı tutun, hukuk ağının alt sıralarını kesin sonuç gibi yorumlamayın.')]),
        ('Kapanış', 'Teşekkür ve sorular.', ['Teşekkür et, soruları al. Soru kimin bölümündeyse o cevaplasın.'], []),
    ]

def guide(N):
    """Kim_Ne_Sunacak: Turkish guide by person, as Markdown and PDF."""
    import base64, html, re
    import pymupdf
    G = guide_tr(); assert len(G) == len(N)
    doc = pymupdf.open(HERE / f'{NAME}.pdf')
    img = [base64.b64encode(doc[i].get_pixmap(dpi=75).tobytes('jpg', jpg_quality=88)).decode() for i in range(len(N))]
    mmss = lambda t: f'{t // 60}:{t % 60:02d}'
    spans = lambda w: ', '.join(f'{x[0]}–{x[-1]}' if len(x) > 1 else str(x[0]) for x in _runs([i + 1 for i, q in enumerate(N) if q[0] == w]))
    who = list(dict.fromkeys(q[0] for q in N))
    durum = f'Sayılar ön sonuç: {PENDING} hakem kararı bekleniyor.' if PRELIM else 'Sayılar son hali: bütün hakem kararları işlendi.'
    head = [(PERSON[w], spans(w), mmss(sum(q[1] for q in N if q[0] == w))) for w in who]
    md = ['# Kim ne sunacak?', '', 'Final sunumu, 29 Aralık 2026. ' + durum, '', '> Bu dosyayı `sunum_final/build_final.py` üretir, elle düzenlemeyin.', '', '| Kişi | Slaytlar | Süre |', '|---|---|---|']
    y1 = lambda v: ('%' + f'{v * 100:.1f}').replace('.', ',')
    diff = [('Precision, genel', y1(OLD['all']['precision']), y1(P['all'].precision)), ('Precision, ceza', y1(OLD['criminal']['precision']), y1(P['criminal'].precision)), ('Precision, hukuk', y1(OLD['civil']['precision']), y1(P['civil'].precision)),
            ('Recall, genel', y1(OLD['all']['recall']), y1(P['all'].recall)), ('Recall, ceza', y1(OLD['criminal']['recall']), y1(P['criminal'].recall)), ('Recall, hukuk', y1(OLD['civil']['recall']), y1(P['civil'].recall)),
            ('Yanlış atıf', str(OLD['all']['FP']), str(int(kinds.sum()))), ('Eksik atıf', str(OLD['all']['missed']), str(err['missed'])), ('Kappa', *[f"{kap.loc['overall'].kappa:.2f}".replace('.', ',')] * 2)]
    dnote = [f'Tartışmalı {n_dis_ref} etiketin {FIXED} tanesi doğru çıktı, {len(_d) - FIXED} tanesi hata olarak kaldı. {n_dis_miss} olası eksik atıfın {CONFIRMED} tanesi onaylandı, {REJECTED} tanesi reddedildi.',
             'Kappa ilk iki etiketten hesaplandığı için değişmez.',
             f'Gelişim sunumunda hata simülasyonu varsayılan oranlarla yapılmıştı. Şimdi ölçtüğümüz oranları kullanıyoruz: ilk 50’de cezada {KEEP["criminal"]}, hukukta {KEEP["civil"]} madde kalıyor.',
             'Sunumun sonundaki yedek slaytta bu karşılaştırma var. Hoca sorarsa oraya geç.']
    md += [f'| {p} | {sp} | {t} |' for p, sp, t in head] + [f'| **Toplam** | 1–{len(N)} | **{mmss(sum(q[1] for q in N))}** |', '']
    e = html.escape
    H_ = [f'<section class=c><h1>Kim ne sunacak?</h1><p>Final sunumu, 29 Aralık 2026. {e(durum)}</p><table><tr><th>Kişi<th>Slaytlar<th>Süre</tr>' + ''.join(f'<tr><td>{e(p)}<td>{sp}<td>{t}</tr>' for p, sp, t in head) + f'<tr class=t><td>Toplam<td>1–{len(N)}<td>{mmss(sum(q[1] for q in N))}</tr></table><p>Sunum İngilizce. Buradaki maddeler ne söyleyeceğinin özeti, kelime kelime ezberlemen gerekmiyor.</p></section>']
    md += ['## Gelişim sunumundan bu yana ne değişti?', '', 'Katı (strict) puanlama, 300 karar, 2006–2025.', '', '| | Gelişim sunumu | Şimdi |', '|---|---|---|', *[f'| {a_} | {b_} | {c_} |' for a_, b_, c_ in diff], '', *[f'- {x}' for x in dnote], '']
    H_.append('<section class=c><h2 class=n>Gelişim sunumundan bu yana ne değişti?</h2><p>Katı (strict) puanlama, 300 karar, 2006–2025.</p><table class=d><tr><th><th>Gelişim sunumu<th>Şimdi</tr>' + ''.join(f'<tr><td>{a_}<td>{b_}<td><b>{c_}</b></tr>' for a_, b_, c_ in diff) + '</table><ul>' + ''.join(f'<li>{e(x)}</li>' for x in dnote) + '</ul></section>')
    for w in who:
        md += [f'## {PERSON[w]}: slayt {spans(w)}', '']
        H_.append(f'<h2>{e(PERSON[w])} <span>slayt {spans(w)}</span></h2>')
        for i, q in enumerate(N):
            if q[0] != w: continue
            t, mean, say, qa = G[i]
            md += [f'### Slayt {i + 1}: {t} ({q[1]} sn)', '', mean, '', '**Ne söyleyeceksin?**', *[f'- {x}' for x in say], '']
            if qa: md += ['**Sorulursa**', *[f'- *{a_}* {b_}' for a_, b_ in qa], '']
            H_.append(f'<article><img src="data:image/jpeg;base64,{img[i]}"><div><h3>Slayt {i + 1}: {e(t)} <span>{q[1]} sn</span></h3><p>{e(mean)}</p><h4>Ne söyleyeceksin?</h4><ul>' + ''.join(f'<li>{e(x)}</li>' for x in say) + '</ul>' + ('<h4>Sorulursa</h4>' + ''.join(f'<p class=q><b>{e(a_)}</b> {e(b_)}</p>' for a_, b_ in qa) if qa else '') + '</div></article>')
    (HERE / 'Kim_Ne_Sunacak.md').write_text('\n'.join(md), encoding='utf-8')
    css = """@page{size:A4;margin:15mm 14mm}*{box-sizing:border-box}body{font:10.5pt/1.45 Georgia,serif;color:#412D24;margin:0}
h1{font-size:24pt;color:#772330;margin:0 0 6pt}h2{font-size:18pt;color:#772330;margin:0 0 8pt;break-before:page;border-bottom:1.5pt solid #772330;padding-bottom:4pt}
h2 span,h3 span{font-weight:400;color:#6B5446;font-size:.75em;margin-left:6pt}h3{font-size:12.5pt;margin:0 0 4pt;color:#412D24}h4{font-size:10.5pt;margin:7pt 0 2pt;color:#772330}
article{display:grid;grid-template-columns:62mm 1fr;gap:6mm;break-inside:avoid;margin:0 0 5mm}img{width:62mm;border:.5pt solid #DFD2C2}p{margin:0 0 4pt}ul{margin:0;padding-left:14pt}.q{margin:0 0 3pt}
table{border-collapse:collapse;width:100%;margin:12pt 0}th,td{text-align:left;padding:6pt 8pt;border-bottom:.5pt solid #DFD2C2}th{background:#772330;color:#FCF8F0}.t td{font-weight:700}h2.n{break-before:auto;margin-top:10mm}.d td,.d th{padding:4pt 8pt}"""
    f = HERE / '_guide.html'
    f.write_text(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Kim ne sunacak?</title><style>{css}</style>{"".join(H_)}</html>', encoding='utf-8')
    subprocess.run([bs.CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={HERE / "Kim_Ne_Sunacak.pdf"}', f.as_uri()], check=True, capture_output=True)
    f.unlink()

def _runs(v):
    out = []
    for x in v:
        if out and x == out[-1][-1] + 1: out[-1].append(x)
        else: out.append([x])
    return out

if __name__ == '__main__':
    figures()
    S, N = build(); data_rows_fix(S)
    bs.to_pptx(S, HERE / f'{NAME}.pptx'); notes(HERE / f'{NAME}.pptx', N); speech(N)
    h = HERE / f'{NAME}.html'; bs.to_html(S, h)
    h.write_text(h.read_text(encoding='utf-8').replace('lang="tr"', 'lang="en"').replace('Grup 3 · 18 Aralık', 'Group 3 final presentation'), encoding='utf-8')
    subprocess.run([bs.CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={HERE / (NAME + ".pdf")}', h.as_uri()], check=True, capture_output=True)
    guide(N)
    words = [(w, sum(len(x[2].split()) for x in N if x[0] == w), sum(x[1] for x in N if x[0] == w)) for w in dict.fromkeys(n[0] for n in N)]
    print(STATUS, len(S), 'slides', words, 'cutoff', boilerplate.base)
    print('kept', KEEP, 'null', null, 'wrong', WRONG, 'miss', MISS)
