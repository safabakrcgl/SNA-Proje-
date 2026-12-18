# Reliability of Yargıtay’s citation network

CSE4081 · Group 3 · Analysis plan · 18 December 2026

Safa Bakırcıoğlu, Umut Çağlar Çelik, Kutluay Talay, Erol Kahyaoğlu and Kerem Adalı

**RQ1. How reliably does the system identify statute articles in court decisions, and how sensitive are network rankings to extraction errors?**

## Data and sampling

We will analyse criminal and civil decisions separately using karar_year_clean. The review sample contains 300 decisions, with 50 per branch in each period (2006-2010, 2011-2016 and 2017-2025). We will report results by branch and period and label pooled estimates as sample summaries.

## Independent review

Two reviewers per decision will classify each extracted citation as correct, wrong law, wrong article or not a statute reference. They will also record missing citations. We will measure agreement before adjudication using four-class Cohen’s kappa. For missing citations, we will compare the reviewers’ lists using Jaccard similarity against randomly paired lists. A third reviewer will resolve disagreements from the decision text.

## Precision, recall and error types

We will report precision and recall with 95% confidence intervals from 1,000 bootstrap samples of decisions. We will retain decisions with no extracted citations when counting misses. Strict scoring counts a wrong match as both a false positive and a missed correct link. We will compare this with lenient scoring and report how many citations still have only one review.

## Coverage and data quality

For each chamber and year, we will measure the share of decisions with a statute reference and the share with an article link. We will test for differences within each branch using a chi-square test and report Cramér’s V. We will send the instructor a list of suspected extraction, identifier and date errors for verification.

## Network sensitivity and reproducibility

We will build separate networks from bipartite_article_level.csv, excluding 55 boilerplate articles before projection and requiring at least 10 decisions per article. We will compare top-50 rankings by degree, strength and PageRank at article and law levels. Sensitivity checks will vary the threshold and boilerplate filter. We will compare rankings after random citation changes with a degree-preserving null model using 100 runs per scenario.

We will use seed 2026 and save the source tables for each figure. The final report will include two to four figures, one or two tables and two pages of methods and results.
