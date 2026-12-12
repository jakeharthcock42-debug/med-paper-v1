# Workstream 2: national and regional benchmarking

Data: `../processed/ws2_benchmark_rates.csv`, `../processed/ws2_disparity_measures.csv`, `../processed/ws2_ms_vs_comparators.csv`; full tables in `ws2_benchmark_output.md`. Script: `../scripts/05_benchmark_ws2.py`.

## Sources and consistency
- All rates come from State Cancer Profiles (SCP) exports fetched 2026-12-12: incidence and stage 2019–2023, mortality 2020–2024, non-Hispanic Black and non-Hispanic White, age-adjusted to the 2000 US standard. Every area uses the same periods, race definitions, site definition and stage classification.
- The US incidence and stage row is "US (SEER+NPCR)"; the US mortality row is the national NVSS total.
- Exact 5-year counts come from U.S. Cancer Statistics (USCS); SCP average annual counts x 5 agree within rounding.
- Known inconsistency carried through: incidence uses bridged race and mortality single race (CDC: not directly comparable). This affects every area the same way.

## Main results (Black/White ratio, 95% CI)
| Area | Incidence | Late-stage incidence | Mortality | Late-stage share |
|---|---|---|---|---|
| Mississippi | 0.61 (0.55–0.67) | 0.69 (0.62–0.77) | 1.06 (0.89–1.25) | 1.13 (1.06–1.20) |
| Alabama | 0.57 (0.52–0.62) | 0.61 (0.54–0.68) | 0.68 (0.57–0.80) | 1.09 (1.02–1.17) |
| Arkansas | 0.70 (0.61–0.80) | 0.75 (0.64–0.88) | 1.00 (0.78–1.28) | 1.09 (1.01–1.18) |
| Louisiana | 0.62 (0.57–0.67) | 0.69 (0.62–0.76) | 0.94 (0.82–1.09) | 1.11 (1.05–1.16) |
| Tennessee | 0.59 (0.54–0.65) | 0.59 (0.53–0.67) | 0.76 (0.64–0.92) | 1.02 (0.96–1.09) |
| US | 0.62 (0.61–0.62) | 0.66 (0.65–0.67) | 0.80 (0.76–0.84) | 1.09 (1.08–1.10) |

## Does Mississippi differ?
- **Incidence and late-stage incidence:** no. The Mississippi ratio did not differ from any comparator (ratio of ratios 0.88–1.16, all CIs include 1).
- **Mortality:** the Mississippi Black/White mortality ratio was higher than in the US (ratio of ratios 1.32, 1.11–1.57), Alabama (1.56, 1.23–1.98) and Tennessee (1.38, 1.08–1.77; unadjusted p = 0.010, not significant after Bonferroni correction for 20 tests), and not different from Arkansas (1.06, 0.79–1.42) or Louisiana (1.12, 0.90–1.40). With USCS rates (19 age groups) the pattern holds: MS ratio 1.03 (0.86–1.23); MS/US 1.28 (1.07–1.54), MS/AL 1.52, MS/TN 1.29, MS/AR 1.06, MS/LA 1.09.
- **Late-stage share:** higher than Tennessee only (1.10, 1.01–1.20, unadjusted p = 0.030); similar to the US (1.03, 0.97–1.10), Alabama, Arkansas and Louisiana (all p > 0.27).
- In absolute terms, the Black–White mortality difference was +0.2 per 100,000 in Mississippi (−0.4 to +0.8) versus −0.6 in the US (−0.7 to −0.5).

## Caveats
- **Overlapping populations:** Mississippi is part of the US. The MS-vs-US CI treats the two as independent, which ignores positive covariance and makes that CI wider than it should be (conservative). Comparisons between states involve separate populations.
- **Multiple comparisons:** 20 MS-vs-comparator tests were run (4 measures x 5 comparators); no correction was applied to the reported CIs and p values. The Bonferroni threshold is 0.05/20 = 0.0025. Only the mortality contrasts with Alabama (p = 0.0002) and the US (p = 0.0017) pass. Tennessee (mortality p = 0.0103) and the late-stage share contrast with Tennessee (p = 0.030) do not.
- **Late-stage share denominators include unknown stage.** Alabama's low shares for both groups (60.4% and 55.3%) suggest more unstaged cases there; the unknown-stage share by race and state is not published, so cross-state late-share comparisons should be read with caution [unknown-stage shares PENDING].
- SE derivation from published (gamma) CIs is approximate, mainly for small counts (Arkansas Black mortality, 81 deaths).
- These are ecological comparisons of population rates; they do not show why the ratios differ.
