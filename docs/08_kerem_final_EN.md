# Kerem: final report paragraph and speaking notes

Numbers marked `[UPDATE]` are preliminary (23 of 23 annotators, 47 of 58 disagreements adjudicated, 28 December). The final numbers are in `sunum_final/Group3_Final_Report.pdf`, which is rebuilt after the last 11 cases. They come from `outputs/08_measured_error.csv`, PageRank, article level, `strict`, `both`. All other numbers come from `07_overlap.csv` and `08_robustness.csv` and do not depend on adjudication.

## Report paragraph: ranking sensitivity

We linked two articles when the same decision cites both. We built separate criminal and civil networks for 2006-2025, removed 55 boilerplate articles and kept articles cited in at least 10 decisions (498 criminal, 350 civil). We ranked articles by degree, strength and PageRank and counted how many of the top 50 two lists share.

To test extraction errors, we applied the strict error rates measured in each branch. We deleted citations at the miss rate (`[UPDATE]` 14.2% criminal, 17.4% civil) and moved citations to random articles at the wrong-link rate (`[UPDATE]` 4.1% and 9.5%). Over 100 runs, the PageRank top 50 kept on average `[UPDATE]` 48 criminal and 42 civil articles. A null model that preserves the degree of every decision and article kept 37 and 34. Two random lists would share about 5 and 7.

The boilerplate filter mattered more. When we kept boilerplate articles, only 11 criminal and 36 civil articles stayed in the top 50. Lists built with thresholds of 5 and 20 decisions shared 47 and 39. At law level, summed article scores and a direct law network shared 9 of the top 10 criminal laws and 7 of the top 10 civil laws.

Criminal rankings are therefore robust to random extraction errors, while civil rankings are more fragile. Strict scoring counts a wrong link twice, so these estimates are pessimistic. Systematic errors, such as always confusing the same two laws, could change the rankings more.

## Speaking notes, about 2:15

### 1. Which articles and laws rank highest? · 35 sec

We ranked articles in three ways. Degree counts how many other articles appear with an article. Strength counts how often they appear together. PageRank also looks at how important those other articles are.

We then ranked laws in two ways: by adding up article scores, and directly. For PageRank, the two lists shared nine of the top ten criminal laws and seven of the top ten civil laws.

### 2. Why repeated references matter · 35 sec

Some articles appear in almost every decision as standard legal text. We call these boilerplate, and we removed 55 of them.

When we put them back, only 11 of the top 50 criminal articles stayed on the list. For civil cases, 36 stayed. In both branches, this changed the list more than extraction errors did.

### 3. What do extraction errors do? · 65 sec

On 18 December we used a test rate of ten percent. Now we use the error rates we measured.

We deleted links at the rate the system misses them. We moved links to random articles at the rate it gets them wrong. We repeated this 100 times.

For criminal cases, about `[UPDATE]` 48 of the top 50 articles stayed. For civil cases, about `[UPDATE]` 42 stayed.

*Point to the dashed lines.*

Our null model shuffles the links but keeps the number of links per node. It shares 37 criminal and 34 civil articles with the real list. Two random lists would share only five and seven.

So the criminal ranking is stable under these errors. The civil ranking is more fragile.

## Practice questions

**What does the null model keep, and what does it shuffle?**

It keeps how many articles each decision cites and how many decisions cite each article. It shuffles which article goes with which decision.

**How did the measured rates change your result?**

With 10% of links moved, about 48 criminal and 44 civil articles stayed. With the measured rates, criminal is the same and civil drops to about `[UPDATE]` 42, because we now include missed citations too.

**Why use strict error rates?**

They are the pessimistic choice. With lenient rates the result is about `[UPDATE]` 48 criminal and 42 civil articles.

**Why is civil more fragile?**

Its measured error rates are higher, and the network is smaller: 6,346 decisions against 24,539. It also changed more when we applied the same 10% rate to both branches.

**What is the main limit?**

We placed errors at random. Real errors may cluster in certain laws, and then the effect could be larger.
