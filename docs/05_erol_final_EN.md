# Erol: final report paragraph and speaking notes

Coverage numbers do not depend on adjudication, so nothing here is marked `[UPDATE]`. Sources: `outputs/05_coverage_summary.csv`, `05_chamber_funnel.csv`, `06_data_issues.csv` and `docs/06_data_issues.md`. Yargıtay only, `karar_year_clean` 2006-2025, general assemblies excluded.

## Report paragraph: coverage and data issues

For all 60,579 criminal and 38,502 civil chamber decisions from 2006-2025, we calculated the share of decisions with at least one statute reference, by chamber and year. The baseline is the same share in every chamber of a branch. We tested it with a chi-square test on the chamber × (cited, not cited) table and report Cramér's V. Coverage was 67.8% (95% CI 67.4-68.1) for criminal and 43.8% (43.3-44.3) for civil decisions. The baseline was rejected in both branches (criminal χ² = 8,110, V = 0.37; civil χ² = 15,503, V = 0.63; 23 chambers each, p < 0.001), and 17 criminal and 18 civil chambers fell outside the 99.8% funnel limits. A low share is not always an extraction error, because some chambers issue short procedural decisions. We reported 19 data issues to the instructor (3 high, 8 medium, 8 low severity). The most important are a fall in criminal coverage from 62% in 2024 to 1.8% in 2025 (n = 737), a possible extraction problem whose cause we could not confirm because the gold sample has no 2025 decisions; 675 references with impossible one- or two-digit law numbers; and 167 decisions whose year conflicts with their case number.

## Speaking notes, about 1:45

The script is in `sunum_final/speech_EN.md` (slides 8-9).

### If asked

- *Is low coverage the same as low recall?* No. Coverage is the share of decisions with any statute reference. Recall is the share of real citations that the system found, measured on the gold sample.
- *Why is a low share not always an error?* Some decisions only send a file to another chamber or reject an appeal in one line. For example, 17HD in 2021 has 357 decisions with no reference, and their median length is 639 characters.
- *Why be careful with 2025?* Criminal coverage drops to 1.8% although the texts are not short (median 1,876 characters). The gold sample has no 2025 decisions, so we cannot measure it. It looks like an extraction problem, but we did not confirm the cause.
- *What is the baseline?* All chambers of a branch having the same share. Funnel limits are binomial intervals around the branch mean, so small chambers do not give false alarms.
