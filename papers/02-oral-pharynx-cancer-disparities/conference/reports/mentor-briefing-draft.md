# DRAFT: Faculty mentor briefing, Paper 02 conference abstract

**For Jake only. Draft, not sent.** Fill [PENDING] fields. Contact no one from this file.

To: [PENDING: faculty mentor name]
From: Jake Harthcock
Date: [PENDING]
Submission deadline: **December 16, 2026, 10:59 PM CT** (internal target December 15, 2026). [PENDING: confirm the deadline with the mentor]

## Research question
Nationally, Black Americans die of oral cavity and pharynx cancer less often than White Americans. Does Mississippi show the same Black/White mortality pattern, or a different one? Incidence and stage at diagnosis are secondary outcomes.

## Design
Ecological analysis of public, aggregate data for Black and White non-Hispanic residents. Mortality: CDC WONDER, age-adjusted to the 2000 US standard, 2019–2023 [PENDING-WONDER: confirm once exports are checked]. Incidence and stage: State Cancer Profiles, 2019–2023. The primary outcome is the ratio of Mississippi's Black/White mortality rate ratio to that of the US excluding Mississippi. Comparisons with Alabama, Arkansas, Louisiana and Tennessee are secondary, with Holm correction. This hierarchy was set after the preliminary results were reviewed; it was not pre-specified.

## Validated findings
| Finding | Estimate (95% CI) | Source |
|---|---|---|
| Mississippi Black/White mortality RR, 2019–2023 | [PENDING-WONDER] | WONDER export, via `scripts/c04_wonder_mortality.py` |
| US excluding Mississippi Black/White mortality RR, 2019–2023 | [PENDING-WONDER] | same |
| **Primary: Mississippi/(US excluding Mississippi) ratio of mortality RRs** | [PENDING-WONDER] | same |
| Mississippi/US ratio of mortality RRs | [PENDING-WONDER] | same |
| Neighboring states (Holm) | [PENDING-WONDER] | same |
| Earlier result, 2020–2024 mortality: Mississippi/US ratio of mortality RRs | 1.32 (1.11–1.57) | `processed/conference_results.csv` line 17 |
| Mississippi incidence RR, Black vs White (9.5 vs 15.6 per 100,000) | 0.61 (0.55–0.67) | lines 2–4 |
| Mississippi/US ratio of incidence RRs | 0.99 (0.90–1.09) | line 38 |
| Late-stage share, Black vs White (% of all cases, including unstaged) | 73.1% vs 64.8%; ratio 1.13 (1.06–1.20) | lines 11–13 |
| Late-stage incidence RR, Black vs White (6.9 vs 10.0 per 100,000) | 0.69 (0.62–0.77) | line 7 |

Earlier neighboring-state results (2020–2024): Alabama 1.56 (Holm p=.0009) and Tennessee 1.38 (Holm p=.03); Louisiana 1.12 and Arkansas 1.06 were not significant after correction (lines 31–37).

## Clinical significance (modest)
If the 2019–2023 results confirm the 2020–2024 pattern, Mississippi's Black/White mortality pattern differs from the national one even though its incidence pattern does not. Black Mississippians are also more often diagnosed at a late stage (as a share of cases), although their late-stage incidence rate is lower. These are population-level patterns. They cannot show why the difference exists, but they may justify further study of stage, treatment and access with registry data.

## Limitations
- Ecological data; no individual-level information; no causal conclusions.
- Incidence uses bridged race and mortality uses single race; the two are not strictly comparable.
- The 2020 drop in cancer diagnoses during COVID-19 may slightly lower the 2019–2023 incidence RR in Mississippi.
- CIs for ratios are approximate. Rounding of published rates changes the 2020–2024 primary ratio within 1.24–1.41, still above 1.
- Unstaged cases by race are not publicly available.
- The comparison hierarchy was revised after preliminary results were reviewed.

## Decisions requested from the mentor
- [PENDING: mentor approval of the abstract and title]
- [PENDING: authorship and senior author]
- [PENDING: whether a Human Research Office determination is needed (draft request: `../hro-determination-request-v2-draft.md`)]
