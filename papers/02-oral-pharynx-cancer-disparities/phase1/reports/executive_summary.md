# Paper 02 Phase 1: executive summary and recommendations

Run 2026-12-12 on branch `paper02-phase1-expansion`. Public aggregate data only. draft-v3 and the original results files are unchanged. Every number below links to a script and a raw file in this folder (see `../README.md`).

## Summary
1. **Validation (WS1):** every number in the draft-v3 abstract reproduced from re-fetched State Cancer Profiles data. U.S. Cancer Statistics reproduces the incidence results exactly and gives exact counts (595 vs 1,852 cases; 228 vs 438 deaths). One source difference: White mortality is 3.6 in USCS vs 3.5 in SCP (19 vs 20 age groups), giving a mortality RR of 1.03 (0.86–1.23) instead of 1.06 (0.89–1.25). Not applied to draft-v3. Black M:I exceeded White M:I in every single year 2019–2023, which addresses the period-mismatch limitation. `ws1_validation_report.md`.
2. **Benchmarking (WS2):** the Black/White incidence ratio in Mississippi (0.61) is typical (0.57–0.70 elsewhere). The mortality ratio is not: 1.06 in Mississippi vs 0.80 in the US (ratio of ratios 1.32, 1.11–1.57), 0.68 in Alabama and 0.76 in Tennessee; Arkansas (1.00) and Louisiana (0.94) are similar to Mississippi. This holds with USCS rates. With 20 comparisons and no adjustment, only the contrasts with the US (p = 0.0017) and Alabama (p = 0.0002) pass a Bonferroni threshold of 0.0025; Tennessee (p = 0.010) does not. `ws2_benchmark_report.md`.
3. **Subsites (WS3):** no public source gives Mississippi subsite data by race in a downloadable form; stage by subsite needs a data use agreement or registry request. HPV-associated sites are a site-and-histology definition, not tumor HPV status. `ws3_subsite_feasibility.md`.
4. **County selection (WS4):** the 34 counties in the correlations are larger, less rural, less poor and less Black, and have more dentists (median 3.2 vs 2.2 per 10,000), than the 48 suppressed counties (43.7% vs 30.7% Black, p = 0.003). They hold 72.9% of residents. `ws4_county_bias_report.md`.
5. **Robustness (WS5):** both correlations reproduce, CI methods agree, and no single county drives them. One count-weighted model adjusted for child poverty and nonmetro status (chosen from the plan's covariate list before fitting; not pre-registered) gives the same direction but is imprecise (dentists −1.24, −2.75 to 0.27). Across six specifications the dentist estimate ranged from −1.73 to −0.23 and its 95% CI excluded 0 in two; dentists and primary care physicians are correlated (rho 0.74). `ws5_robustness_report.md`.
6. **Literature (WS6):** a documented PubMed search found no population-based Mississippi analysis of this cancer by race; the nearest Mississippi study is a single-center surgical cohort (PMID 41776941). Not proof of novelty. `ws6_literature_gap.md`.
7. **Proposed abstract:** `abstract-phase1-proposed.md` (499 words including title and labels), with a numbered list of changes vs draft-v3. Needs independent review and Jake's typed approval.

## Prioritized recommendations
1. **Make the state comparison the core result.** The Mississippi mortality ratio standing apart from the US, Alabama and Tennessee gives the paper a clearer question than the within-state contrast alone.
2. **Decide the mortality source** (SCP 20 age groups vs USCS 19). Either is defensible; cite one consistently and report the other in a footnote. Needs Jake's decision.
3. **Use exact USCS counts** in place of "about" counts (595/1,852; 228/438). Needs Jake's typed confirmation because it changes printed numbers.
4. **Add the single-year M:I check** to the results and soften the period-mismatch limitation.
5. **Report county selection and the adjusted model** alongside the Spearman results, and treat the county analysis as exploratory.
6. **Get Mississippi subsite incidence by race** from CiNA Explorer (browser session; incidence only) as a quick exploratory addition; consider a SEER*Stat data use agreement for subsite x stage.
7. **Get a common-period mortality rate** (2019–2023) from CDC WONDER (web form) to match incidence years.
8. **Expand the literature search** to Embase or Scopus with a librarian, and replace any "first" language with "we found no".
9. **Carry the race-definition caveat into the manuscript notes** (Methods and Limitations): incidence uses bridged race and mortality uses single race, and CDC advises caution when comparing them, so every M:I mixes the two definitions. The same-year M:I check does not remove this issue.
10. **Add the references** listed in `ws6_literature_gap.md` to the Introduction and Discussion.

## Not completed or not feasible
- Exact late-stage counts by race (not public).
- Unknown-stage share by race and state (not public), which limits cross-state late-share comparisons.
- Mississippi subsite and HPV-associated analyses (no public download; access routes in WS3).
- Common-period (2019–2023) age-adjusted mortality (needs CDC WONDER web form).
- Spatial autocorrelation in county analyses.
- Independent re-download of AHRF and County Health Rankings covariates (repo file used).
- Non-PubMed literature databases.
