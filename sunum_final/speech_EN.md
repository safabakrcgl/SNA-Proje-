# Group 3 final presentation: speech

> `sunum_final/build_final.py` writes this file. Do not edit it by hand.

**Status:** Preliminary: 11 of 58 disagreements are still open.

| Speaker | Slides | Time |
|---|---|---|
| Safa | 1–2 | 0:50 |
| Çağlar | 3–4 | 1:45 |
| Kutluay | 5–7 | 2:05 |
| Erol | 8–9 | 1:45 |
| Kerem | 10–13 | 2:30 |
| Safa | 14–15 | 0:45 |
| **Total** | | **9:40** |

## 1. Safa · 15 sec

Hello everyone. We are Group 3. Our question is simple. Can we trust the links between Yargıtay decisions and statute articles, and do errors change the rankings?

## 2. Safa · 35 sec

In our network, a link means that a decision cites an article. Here the system found the right article number, 364, but the wrong law. Both reviewers corrected it to Law 2004. One small error creates a false link. So we checked how often this happens. Çağlar will explain how.

## 3. Çağlar · 45 sec

We used 300 decisions. Half are criminal and half are civil, with 50 from each branch in each of three periods. Two reviewers checked every decision. They labelled 884 citations and also listed citations that the system missed. They disagreed in 58 places. A third group member, who had not labelled that decision before, made the final choice. Some labels and third reviews used AI suggestions. We still have 11 open cases, so some results are preliminary.

## 4. Çağlar · 60 sec

The reviewers gave the same label to 860 of 884 citations. That is 97%. But most labels were "correct", so we would expect 89% by chance. Cohen's kappa removes this chance part. Overall kappa is 0.76. It is lower for criminal cases, 0.63, with a wide interval, because errors there are rare. For civil cases it is 0.83. We calculated this before the third review. Kutluay will show the accuracy results.

## 5. Kutluay · 55 sec

Precision asks how many of the found citations are right. Recall asks how many of the real citations the system found. Under strict scoring, precision is 94% and recall is 85%. Precision is higher in criminal cases, 96% against 90%, and this difference is significant. Strict scoring also counts a wrong link as a missed one. With lenient scoring, recall is 88%. These numbers may change when the last disagreements are resolved.

## 6. Kutluay · 25 sec

We also split the results by period. Criminal recall stays between 85% and 87%. Civil recall is between 78% and 86%. The intervals overlap, so we do not claim a change over time.

## 7. Kutluay · 45 sec

We found 54 wrong citations. In 31 of them the law was wrong. In 16 the text was not a statute reference. Only 7 had the wrong article. The risk is highest when the law number is not written next to the article. Then 25 of 38 links were wrong. But missing citations are the bigger problem. We counted 113. 85 of them were reported by both reviewers. Erol will now look at the full data set.

## 8. Erol · 60 sec

Now we leave the sample and look at all decisions. Each row is a chamber and each column is a year. Dark cells mean that most decisions have a statute reference. The share is 67.8% for criminal cases and 43.8% for civil cases. If all chambers were the same, we would not see such large differences. Cramér's V is 0.37 for criminal and 0.63 for civil chambers. But a low share is not always an error. Some decisions are short and cite no law.

## 9. Erol · 45 sec

We also listed 19 data problems for our instructor. Three are serious. First, criminal coverage falls from 62 percent in 2024 to 1.8 percent in 2025. We do not know the cause, so please be careful with 2025. Second, 675 references have an impossible law number, often a paragraph number. Third, 167 decisions have a year that conflicts with their own case number. Kerem will show what errors do to the rankings.

## 10. Kerem · 35 sec

We ranked articles with degree, strength and PageRank. In criminal cases, strength and PageRank share 45 of the top 50 articles. In civil cases they share 29. We also ranked whole laws in two ways. The two lists share 9 of the top ten criminal laws and 7 of the top ten civil laws. So the choice of measure matters more in civil cases.

## 11. Kerem · 35 sec

Some articles appear in almost every decision as standard text. We call them boilerplate and remove 55 of them. This choice is important. If we keep them, only 11 of the top 50 criminal articles stay the same. In civil cases 36 stay. Changing the minimum number of decisions has a smaller effect.

## 12. Kerem · 60 sec

On 18 December we used a test rate of ten percent. Now we use the error rates that we measured. We deleted links at the rate the system misses them. We moved links to random articles at the rate it gets them wrong. We repeated this 100 times. For criminal cases, about 48 of the top 50 articles stay. For civil cases, about 42 stay. The dashed lines show our null model. It shuffles the links but keeps the number of links per node, and it shares only 37 criminal and 34 civil articles. So the criminal ranking is stable. The civil ranking is more fragile. Real errors may not be random, so the true effect could be larger.

## 13. Kerem · 20 sec

All results come from eight notebooks. Run them in order with seed 2026 and you get the same numbers. We did not edit the source data by hand. Safa will close with our answer.

## 14. Safa · 40 sec

So, how reliable is the network? The links that exist are mostly right. Precision is 94%. But the system misses or mislinks about 15% of the real citations. Criminal rankings can be used with confidence if boilerplate is removed. Civil rankings, especially lower positions, need more care. And 2025 needs a check before any time analysis.

## 15. Safa · 5 sec

Thank you for listening. We are happy to take your questions.
