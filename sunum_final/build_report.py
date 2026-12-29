"""Builds the two-page methods and results text (plus one figure page) from outputs/.

Run after build_final.py:  python sunum_final/build_report.py
"""
import base64
import io
import subprocess

import numpy as np
import pandas as pd
from PIL import Image

import build_final as f
from build_final import P, LEN, HERE, OUT, FIG, KEEP, null, BP, SP, LAW, WRONG, MISS, err, cov, kap, gold, missed, PENDING, DIS, PRELIM, PTXT, B2

pc = lambda v, d=1: f'{v * 100:.{d}f}%'
ci = lambda r, c: f"{getattr(r, c + '_boot_lo') * 100:.1f}–{getattr(r, c + '_boot_hi') * 100:.1f}"
k = kap.loc['overall']
ja = pd.read_csv(OUT / '02_missed_agreement.csv').set_index('scope').loc['overall']
e = pd.read_csv(OUT / '04_errors.csv').query("table == 'type_by_cell' and period == '2006-2025'").set_index(['branch', 'level']).n_error.astype(int)
cells = f.pr[(f.pr.scope == 'cell') & (f.pr.variant == 'strict')]
rc, rv = (cells[cells.branch == b].recall for b in B2)
mea = pd.read_csv(OUT / '08_measured_error.csv').query("level == 'article' and measure == 'pagerank' and mode == 'both'").set_index(['branch', 'variant']).shared
cr, cv = cov.loc['criminal'], cov.loc['civil']
both = int((missed.found_by == 'both').sum())
agree = int((gold.agree == 1).sum())
naive = pd.read_csv(OUT / '03_tests.csv').query("test == 'naif baseline: precision = 1'").ci_hi
wil = P['all'].p_wilson_hi
n_out = pd.read_csv(OUT / '05_chamber_funnel.csv')
outside = {b: (int((n_out[n_out.branch == b].outside_998.fillna('inside').isin(['below', 'above'])).sum()), int((n_out.branch == b).sum())) for b in B2}

status = (f'<p class=status><b>Preliminary version.</b> {DIS - PENDING} of {DIS} disagreements are resolved. {PENDING} are still open, so precision, recall and the error simulation may change slightly.</p>' if PRELIM else '')
third = (f'We resolved {DIS - PENDING} of the {DIS} cases so far.' if PRELIM else f'We resolved all {DIS} cases.')

def table1():
    rows = ''
    for n, b, s in (('Criminal', 'criminal', 'criminal'), ('Civil', 'civil', 'civil'), ('Overall', 'all', 'overall')):
        q, r = kap.loc[s], P[b]
        rows += f"<tr{' class=t' if b == 'all' else ''}><td>{n}<td>{int(r.n_decisions)}<td>{int(r.n_refs)}<td>{pc(q.percent_agreement)}<td>{pc(q.expected_agreement)}<td>{q.kappa:.2f} ({q.ci_low:.2f}–{q.ci_high:.2f})<td>{pc(r.precision)} ({ci(r, 'p')})<td>{pc(r.recall)} ({ci(r, 'r')})</tr>"
    return f'<table class=wide><caption><b>Table 1.</b> Reviewer agreement and accuracy under strict scoring, 2006–2025. Parentheses: 95% bootstrap intervals. Kappa uses the 270 decisions with at least one extracted citation (135 per branch).</caption><tr><th>Branch<th>Decisions<th>Citations<th>Agreement<th>By chance<th>Cohen’s kappa<th>Precision<th>Recall</tr>{rows}</table>'

def table2():
    rows = ''.join(f"<tr><td>{n}<td>{e['criminal', l]}<td>{e['civil', l]}<td>{e['all', l]}</tr>" for n, l in (('Wrong law', 'wrong_law'), ('Not a statute', 'not_statute'), ('Wrong article', 'wrong_article'), ('Missed citation', 'missed')))
    return f"<table><caption><b>Table 2.</b> Errors by type, 2006–2025. Extracted citations: {int(P['criminal'].n_refs)} criminal, {int(P['civil'].n_refs)} civil.</caption><tr><th>Type<th>Criminal<th>Civil<th>All</tr>{rows}</table>"

def white(path):
    """The figures have the cream background of the slides. Make it white for paper."""
    a = np.asarray(Image.open(path).convert('RGB')).astype(float)
    a = np.clip(a / np.array([252, 248, 240]) * 255, 0, 255).astype('uint8')
    b = io.BytesIO(); im = Image.fromarray(a); im.thumbnail((2000, 2000)); im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

BODY = f'''
<h2>1. Question</h2>
<p>The course network links decisions of the Turkish Court of Cassation (Yargıtay) to the statute articles they cite. A program extracted the links from the decision texts. We ask how reliably the system identifies statute articles, and how sensitive network rankings are to its errors.</p>
<h2>2. Methods</h2>
<p><b>Sample and review.</b> The gold sample has 300 decisions: 50 for each branch (criminal, civil) in each period (2006–2010, 2011–2016, 2017–2025). The system extracted {len(gold)} citations from them. Two of 23 students reviewed each decision. They labelled every citation as correct, wrong law, wrong article or not a statute, and listed missed citations. We measured agreement with Cohen’s kappa on these first labels. For missed citations we used the Jaccard similarity of the two lists and compared it with randomly paired lists. A third reviewer who had not labelled the decision then judged the {DIS} disagreements ({f.n_dis_ref} labels, {f.n_dis_miss} possible misses). {third} Some labels and third reviews used AI suggestions, so kappa does not describe fully independent human reviewers.</p>
<p><b>Accuracy.</b> Precision is the share of extracted citations that are correct. Recall is the share of real citations that the system found. In strict scoring, a citation with a wrong law or article is a false positive and also a missed correct link. In lenient scoring it is only a false positive. The 95% intervals come from 1,000 bootstrap samples of decisions, because citations in one decision are not independent. We compared branches and periods with Fisher’s exact test.</p>
<p><b>Coverage.</b> For all {int(cr.n_decisions):,} criminal and {int(cv.n_decisions):,} civil chamber decisions from 2006–2025, we calculated the share with at least one statute reference by chamber and year. The baseline is an equal share in all chambers of a branch. We tested it with a chi-square test and report Cramér’s V.</p>
<p><b>Rankings.</b> We built separate article networks for each branch, in which two articles are linked when one decision cites both. We removed 55 boilerplate articles and kept articles cited in at least 10 decisions (498 criminal, 350 civil). We ranked articles by degree, strength and PageRank. To test extraction errors, we deleted links at the measured miss rate (1 − recall) and moved links to random articles at the measured wrong-link rate (1 − precision). We repeated this 100 times and counted how many of the top 50 articles stayed. The null model shuffles links but keeps the degree of every decision and article.</p>
<h2>3. Results</h2>
<p><b>Agreement.</b> The reviewers gave the same label to {agree} of {len(gold)} citations ({pc(k.percent_agreement)}). Because most labels were “correct”, chance alone would give {pc(k.expected_agreement)}. Kappa was {k.kappa:.2f} overall (Table 1). The criminal value is lower and its interval is wide, because errors are rare there. For missed citations, the mean Jaccard similarity was {ja.mean_jaccard_nonempty:.2f} in the {int(ja.n_decisions_with_missed)} decisions with a reported miss, against {ja.null_jaccard_nonempty:.3f} for random pairs.</p>
<p><b>Accuracy.</b> Strict precision was {pc(P['all'].precision)} and strict recall was {pc(P['all'].recall)}. With lenient scoring, recall was {pc(LEN.recall)}. Before the third review, strict precision was {pc(f.OLD['all']['precision'])} and strict recall was {pc(f.OLD['all']['recall'])}. The third reviewers accepted {f.FIXED} of the {f.n_dis_ref} disputed labels as correct and rejected {f.REJECTED} of the {f.n_dis_miss} possible misses. Precision was higher in criminal than in civil cases (Fisher’s test on lenient labels, {PTXT}). The naive baseline, which trusts every link, does not hold: the upper 95% Wilson limit for precision is {pc(wil)}, not 100%. Criminal recall stayed between {pc(rc.min(), 0)} and {pc(rc.max(), 0)} across periods. Civil recall ranged from {pc(rv.min(), 0)} to {pc(rv.max(), 0)}, but the intervals overlap (Figure 1), so we do not claim a trend.</p>
{table2()}
<p><b>Error types.</b> Missed citations were the largest group (Table 2). Both reviewers reported {both} of them. Among extracted citations, the wrong law was the most common error. The risk was concentrated: when the system took the law from context instead of a law number or abbreviation, {f.GUESS_X} of {f.GUESS_N} citations were wrong, against {f.OTHER_X} of {f.OTHER_N} otherwise.</p>
<p><b>Coverage.</b> {pc(cr.share_refs)} of criminal and {pc(cv.share_refs)} of civil decisions had a statute reference. Chambers differed strongly (Figure 2; criminal V = 0.37, civil V = 0.63, both p &lt; 0.001). A low share is not always an error, because some decisions are short procedural texts. We also listed {len(f.issues)} data problems for the instructor. The most important is a fall in criminal coverage from 62% in 2024 to 1.8% in 2025. The cause is not confirmed, and the sample has no decisions from 2025.</p>
<p><b>Rankings.</b> With strict error rates ({pc(MISS['criminal'])} deleted and {pc(WRONG['criminal'])} moved in criminal cases, {pc(MISS['civil'])} and {pc(WRONG['civil'])} in civil cases), {KEEP['criminal']} criminal and {KEEP['civil']} civil articles stayed in the PageRank top 50 (Figure 3). The null model kept {null['criminal']} and {null['civil']}. Two random lists would share about 5 and 7. With lenient rates, {round(mea['criminal', 'lenient'])} and {round(mea['civil', 'lenient'])} stayed. The boilerplate filter mattered more: when we kept boilerplate articles, only {BP['criminal']} criminal and {BP['civil']} civil articles stayed. Summed article scores and a direct law network shared {LAW['criminal']} of the top 10 criminal laws and {LAW['civil']} of the top 10 civil laws.</p>
<h2>4. Conclusion and limits</h2>
<p>Existing links are mostly correct, but about {pc(1 - P['all'].recall, 0)} of real citations are missing or linked to the wrong article. Criminal rankings are robust once boilerplate is removed. Civil rankings are more fragile, and results for 2025 need a check first. Reviewers can miss the same citation, so true recall may be lower. We placed simulated errors at random. Systematic errors, such as always confusing the same two laws, could change rankings more.</p>
<p><b>Reproducibility.</b> Notebooks 01–08 produce all numbers with seed 2026. We did not edit the source data by hand.</p>'''

CSS = '''@page{size:A4;margin:14mm 14mm 13mm}*{box-sizing:border-box}body{margin:0;font:10.7pt/1.36 "Times New Roman",Times,serif;color:#000}
h1{font-size:17pt;line-height:1.15;margin:0 0 3pt;text-align:center}.au{text-align:center;margin:0 0 7pt;font-size:9.5pt}.status{border:.6pt solid #772330;padding:3pt 6pt;margin:0 0 6pt}
.cols{column-count:2;column-gap:7mm;text-align:justify;hyphens:auto}h2{font-size:12pt;margin:8pt 0 2pt;break-after:avoid;text-align:left}h2:first-child{margin-top:0}p{margin:0 0 5pt}
table{border-collapse:collapse;width:100%;font-size:9.2pt;margin:3pt 0 8pt;break-inside:avoid;border-bottom:.8pt solid #000}caption{text-align:left;font-size:9.4pt;padding-bottom:3pt}
th{border-top:.8pt solid #000;border-bottom:.5pt solid #000;text-align:right;padding:2pt 3pt;font-weight:700}td{text-align:right;padding:1.6pt 3pt;white-space:nowrap}th:first-child,td:first-child{text-align:left}.t td{border-top:.4pt solid #000;font-weight:700}
.figs{margin-top:7mm}figure{margin:0 0 6mm;break-inside:avoid}figure img{display:block;width:158mm;margin:0 auto}figcaption{font-size:9pt;margin-top:1.5mm}'''

FIGS = [(FIG / 'period.png', f'<b>Figure 1.</b> Precision and recall by branch and period under strict scoring. Lines show 95% bootstrap intervals. Each group has 50 decisions. Source: notebook 03.'),
        (FIG / 'coverage.png', '<b>Figure 2.</b> Share of decisions with at least one statute reference by chamber and year, 2006–2025. Gray cells have no data. General assemblies are excluded. Source: notebook 05.'),
        (FIG / 'measured_error.png', 'Number of articles that stay in the PageRank top 50 after random errors at the measured strict rates, 2006–2025, 100 runs. Dashed lines show two random lists and the degree-preserving null model. Source: notebook 08.')]
FIGS[2] = (FIGS[2][0], '<b>Figure 3.</b> ' + FIGS[2][1])

if __name__ == '__main__':
    figs = ''.join(f'<figure><img src="{white(p)}"><figcaption>{c}</figcaption></figure>' for p, c in FIGS)
    doc = f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>How reliable is Yargıtay’s citation network?</title><style>{CSS}</style>
<h1>How Reliable Is Yargıtay’s Citation Network?</h1><p class=au>Safa Bakırcıoğlu, Umut Çağlar Çelik, Kutluay Talay, Erol Kahyaoğlu and Kerem Adalı<br>CSE4081 Social Network Analysis, Group 3, 29 December 2026</p>{status}{table1()}
<div class=cols>{BODY}</div><div class=figs>{figs}</div></html>'''
    h = HERE / 'Group3_Final_Report.html'; h.write_text(doc, encoding='utf-8')
    pdf = HERE / 'Group3_Final_Report.pdf'
    subprocess.run([f.bs.CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', h.as_uri()], check=True, capture_output=True)
    import pymupdf
    d = pymupdf.open(pdf)
    last = next(i for i, p in enumerate(d) if 'Reproducibility.' in p.get_text()) + 1
    print('report:', len(d), 'pages, text ends on page', last)
    assert last <= 2 and len(d) <= 3, 'The text must stay within two pages.'
