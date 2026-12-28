# CSE4081 · Group 3 | 18 December 2026

**How reliable is Yargıtay’s citation network?**

These are our first results, based on the files we had on 18 December. Plan for 9 minutes and 40 seconds of speaking time. Leave 20 seconds for speaker changes. The notes in italics tell you where to point. Do not read them aloud.

| Time | Speaker | Slides | Duration |
|---|---|---|---|
| 0:00-1:20 | Safa | 1-3 | 1 min 20 sec |
| 1:20-3:10 | Çağlar | 4-5 | 1 min 50 sec |
| 3:10-4:55 | Kutluay | 6-7 | 1 min 45 sec |
| 4:55-6:15 | Erol | 8 | 1 min 20 sec |
| 6:15-8:25 | Kerem | 9-11 | 2 min 10 sec |
| 8:25-9:05 | Erol | 12-13 | 40 sec |
| 9:05-9:40 | Safa | 14-15 | 35 sec |


## Safa · Opening

### 1. Our research question · 10 sec

![Slide 1](18_aralik_slaytlar/slayt-01.png)

Hello everyone. We’re Group 3. How reliable are the links between Yargıtay decisions and legal articles?

#### Practice questions

**Can we trust the network?**

Most links are correct, but the system misses about one in six citations. Coverage also varies by chamber.

### 2. Our role in Group 3 · 25 sec

![Slide 2](18_aralik_slaytlar/slayt-02.png)

We compare student reviews to find errors and check coverage by chamber and year. We also test whether mistakes change the top 50 articles and laws. We report data problems to our instructor. Let’s look at one example.

#### Practice questions

**What did Group 3 do beyond reviewing decisions?**

We combined the class reviews, measured errors, compared coverage and tested how errors affect rankings.

**Did Group 3’s own reviews change the scores?**

Without our reviews, precision was 92.87% and recall was 84.47%. With them, precision stayed at 92.87% and recall was 83.86%.

### 3. How one mistake changes the network · 45 sec

![Slide 3](18_aralik_slaytlar/slayt-03.png)

Our network has two types of nodes. One is a court decision. The other is an article of a law. When a decision mentions an article, we draw a link between them.

*Point to the two law numbers.*

Here, the system found the right article, number 364. But it linked it to the wrong law. Both reviewers checked the text and agreed that the correct law was 2004.

So even when the article number is right, the link can still be wrong.

Çağlar will show how we checked these links.

#### Practice questions

**Why does the law number matter?**

Article numbers can repeat across laws. Law 5311 and Law 2004 point to different nodes even when the article number is 364.

**Does every law reference create an article link?**

No. A decision can mention a law without giving an article number. We need both numbers for an article link.

## Çağlar · Reviews and agreement

### 4. How many decisions did we check? · 45 sec

![Slide 4](18_aralik_slaytlar/slayt-04.png)

All 23 students have now sent their reviews. We checked the files against the assignment list.

*Point to the circle and the number 300.*

Two people reviewed each of the 300 decisions. That gives us 600 reviews. For every citation the system found, we now have two labels.

We can compare all 884 pairs of labels. How often did the reviewers agree?

#### Practice questions

**Did everyone submit their work?**

Yes. All 23 students submitted. We matched 600 reviews to 300 decisions and checked all 884 pairs of labels.

**Why did only 270 decisions enter kappa?**

The system found no citations in 30 decisions. We checked those decisions for missing citations, but there were no labels to compare.

### 5. Did the reviewers agree? · 65 sec

![Slide 5](18_aralik_slaytlar/slayt-05.png)

The system found no citations in 30 decisions. That left 884 citations in 270 decisions.

Reviewers had four choices. The citation was correct, the law was wrong, the article was wrong, or the text was not a legal reference.

*Point to 97% and 89%, then to the first row.*

Reviewers agreed on 860 citations. That’s 97%. They often chose “correct”, so we would expect 89% agreement by chance.

Cohen’s kappa takes chance into account. Our score was zero point seven six.

Reviewers agreed less often on missing citations. Kutluay will now explain how well the system did.

#### Practice questions

**Why is agreement 97% but kappa 0.76?**

Both reviewers often chose “correct”. Expected agreement was 89%. Kappa adjusts for chance. Its 95% interval was 0.63 to 0.87.

**Why did kappa fall from 0.79?**

The last 149 pairs added six disagreements. Agreement fell slightly and expected agreement rose. Without Group 3, kappa was 0.74 on 540 pairs.

## Kutluay · Accuracy and errors

### 6. Precision and recall · 65 sec

![Slide 6](18_aralik_slaytlar/slayt-06.png)

We asked two questions. First, when the system finds a citation, how often is it right? We call this precision.

Second, how many of the real citations does it find? We call this recall.

*Point to the bottom row, then compare the first two rows.*

Under our strict rules, 821 of 884 citations were correct. That gives us 93% precision. We estimate that the system found 84% of the real citations.

Precision was higher in criminal cases, at 95%. In civil cases, it was 89%.

We also tried less strict rules. Precision rose to 95% and recall to 88%.

The numbers in brackets show our 95% confidence intervals. These results may change after we resolve disagreements.

#### Practice questions

**How did you calculate recall?**

We counted 119 possible misses and 39 correct links lost through a wrong law or article. Recall was 821 divided by 979, about 84%.

**Why compare two scoring rules?**

Strict scoring counts disputed errors against the system. The more generous rule favors the system and counts only reported misses. Scores rise to 95% and 88%.

### 7. What went wrong? · 40 sec

![Slide 7](18_aralik_slaytlar/slayt-07.png)

*Point to the bars, then to 119.*

Under strict scoring, we counted 63 errors. The system picked the wrong law 31 times and the wrong article eight times. The other 24 were not legal references.

Reviewers also reported 119 possible misses. Both reviewers found 85. Only one reviewer reported each of the other 34.

Erol will now explain coverage.

#### Practice questions

**Are all 119 misses confirmed?**

Both reviewers flagged 85. Only one flagged each of the other 34. Both reviewers could also miss the same citation.

**How did you compare lists of misses?**

Jaccard divides shared items by all distinct items. Across 69 decisions with a reported miss, the mean was 0.67 versus 0.003 for random pairs.

## Erol · Coverage and data quality

### 8. How coverage varies across chambers · 80 sec

![Slide 8](18_aralik_slaytlar/slayt-08.png)

Here we look at the full set of decisions from 46 court chambers. The chart on the left shows criminal cases. The chart on the right shows civil cases.

Each row is a chamber. Each column is a year. A darker color means more decisions had at least one citation. Gray means we have no data for that chamber and year.

*Point to the two percentages above the charts.*

We found citations in about 68% of criminal decisions and 44% of civil decisions. Some decisions may have no citations at all. So low coverage alone does not prove that the system made a mistake.

*Point to the last column on the left.*

One result stood out. Criminal coverage fell from 62% in 2024 to just 1.8% in 2025. Our review sample has no decisions from 2025, so we still need to find out why.

Kerem will now explain how we tested the rankings.

#### Practice questions

**Does 43.8% coverage mean low recall?**

Coverage counts decisions with a citation. Recall measures how many real citations the system found. Civil recall was about 82%.

**How did you compare chambers?**

We used a chi-square test within each branch. Both p-values were below 0.001. Cramér’s V was 0.37 for criminal cases and 0.63 for civil cases.

## Kerem · Rankings and simulations

### 9. Which articles and laws rank highest? · 45 sec

![Slide 9](18_aralik_slaytlar/slayt-09.png)

We ranked articles in three ways. Degree counts how many other articles appear with an article. Strength counts how often they appear together. PageRank also looks at how important those other articles are.

*Point to the middle pair of bars on the left.*

For criminal cases, strength and PageRank shared 45 of the top 50 articles. For civil cases, they shared 29.

*Point to the chart on the right.*

We also ranked laws in two ways. First we added up article scores. Then we ranked laws directly. For PageRank, the two lists shared nine of the top ten criminal laws and seven of the top ten civil laws.

#### Practice questions

**Why show ten laws instead of fifty?**

We saved all top 50 lists in 07_top50.csv. We show ten laws here to make the comparison easier to read.

**Why use three measures?**

Degree counts neighbors, strength counts repeated links and PageRank considers how important the neighbors are.

### 10. Why repeated references matter · 35 sec

![Slide 10](18_aralik_slaytlar/slayt-10.png)

We normally keep articles that appear in at least ten decisions. When we compared limits of five and twenty, 47 of the top 50 criminal articles stayed on both lists.

*Point to the bar marked 11.*

Then we included 55 articles that often appear in standard legal text. We call these boilerplate articles.

Only 11 of the original 50 stayed on the criminal list. So this choice made a much bigger difference.

#### Practice questions

**Why test five and twenty decisions?**

Ten was our main threshold. We tried five and twenty to see how sensitive the rankings were. Both lists shared 47 criminal articles.

**Why remove 55 articles?**

They appear often in standard legal phrases. Keeping them changed 39 of the 50 criminal articles in the PageRank list.

### 11. What happens when we add errors? · 50 sec

![Slide 11](18_aralik_slaytlar/slayt-11.png)

We randomly changed some links and ran each test 100 times.

We used Jaccard similarity to compare the new top 50 with the original list. A score of one means both lists contain the same articles.

*Point to the 10% mark on both charts.*

Ten percent was a test, not our measured error rate. At that level, the score was zero point nine four for criminal cases and zero point seven nine for civil cases.

The civil list changed more. The dashed lines show our null model. We mixed up the links but kept the same count per node.

Erol will show how to repeat our tests.

#### Practice questions

**What did the null model preserve?**

We shuffled links but kept the number of articles per decision and decisions per article. Mean Jaccard scores were 0.59 and 0.53 for criminal and civil cases.

**Where did 10% come from?**

We chose it for a simulation. Real errors may cluster in certain laws. The effect could be different.

## Erol · Methods and results by period

### 12. How to repeat our analysis · 20 sec

![Slide 12](18_aralik_slaytlar/slayt-12.png)

We ran eight Python notebooks in order. They check the reviews, compare coverage and test the rankings. We used the same random seed so we can repeat the tests.

#### Practice questions

**How can we repeat the analysis?**

Use bipartite_article_level.csv and karar_year_clean. Run notebooks 01 to 08 in order with seed 2026 and the same review files.

**How did you get the confidence intervals?**

We drew 1,000 bootstrap samples of decisions. We kept citations from the same decision together because their errors may be related.

### 13. Did the results change over time? · 20 sec

![Slide 13](18_aralik_slaytlar/slayt-13.png)

*Point to the last column.*

Criminal recall stayed between 84% and 86%. Civil recall fell to 78% in the last period. We need more data to confirm a trend. Safa will explain our next steps.

#### Practice questions

**Did the system get worse in civil cases?**

The last period had 50 civil decisions. Recall was 78% with a 95% interval of 70% to 85%. This alone cannot confirm a trend.

**Why did coverage fall in 2025?**

We do not know yet. No 2025 decisions were in the review sample. We need to check the original texts and the extraction process.

## Safa · Next steps and closing

### 14. Next steps for 29 December · 30 sec

![Slide 14](18_aralik_slaytlar/slayt-14.png)

Most links were correct, but the system missed about one in six citations.

All reviews are in. Before December 29, a third reviewer will check 58 disagreements. Then we’ll update our results and report the data problems to our instructor.

#### Practice questions

**Where do the 58 disagreements come from?**

There were 24 different labels and 34 possible misses reported by just one reviewer. A third person will check the text. Kappa uses the original labels.

**What if both reviewers say “wrong law” but suggest different laws?**

They agree on the error type, so kappa counts a match. We still need to check the correct law in the decision.

### 15. Thank you · 5 sec

![Slide 15](18_aralik_slaytlar/slayt-15.png)

Thank you for listening. Do you have any questions?

#### Practice questions

**What will you report to the instructor?**

We listed 19 possible data issues. The main ones involve 2025 coverage, unusual law numbers and conflicting dates.

**Do kappa and Jaccard measure the same thing?**

Kappa measures agreement on labels after adjusting for chance. Jaccard measures how much two sets overlap.
