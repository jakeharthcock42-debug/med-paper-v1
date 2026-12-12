# Paper 02 conference package: changelog v3 to v4

Date: 2026-12-12. Authorized by Jake Harthcock's typed approval in chat (3:44 PM CT, December 12, 2026). Branch `paper02-conference-abstract`, starting head `c06f44a4722e30380667ebdf206fe7c284840453`. v3 files are unchanged; every v4 item is a new file. **No validated number changed.** Analysis scope unchanged: 2019–2023 CDC WONDER mortality, primary comparator the US excluding Mississippi, no late-stage share ratio in the AAO-HNSF abstract, no county analyses, no mortality-to-incidence ratios. The Mississippi Academy of Sciences abstract stays the backup.

Reviewer items come from the independent reviewer's validation of v3 (`AAO-HNSF_v3_validated_package.md`): required R1–R4, optional O1–O4.

## AAO-HNSF abstract (`reports/abstract-aao-v3.md` to `reports/abstract-aao-v4.md`)
| # | Section | v3 | v4 | Reason |
|---|---|---|---|---|
| 1 | Title | Lower Incidence, Similar Mortality: Black–White Oral Cavity and Pharynx Cancer in Mississippi Versus the US (15 words) | Racial Disparity in Oral Cavity and Pharynx Cancer Mortality: Mississippi Versus the United States (14 words) | R1: "Similar Mortality" implied equivalence; Jake chose the new title |
| 2 | Introduction | "We compared this pattern in Mississippi with the rest of the US." | "We asked whether Mississippi shows the same pattern." | States the question; flow |
| 3 | Methods | Sources listed first in parentheses | Each source named beside its measure (mortality: CDC WONDER; incidence and stage: State Cancer Profiles) | Readability |
| 4 | Methods | "Confidence intervals (CIs) are approximate." | Removed; "approximate confidence intervals" kept in Limitations | R2 (part of the 44-character trim Jake accepted) |
| 5 | Methods | "Mississippi vs US-excluding-Mississippi ratio of ... RRs" | "ratio of Black/White mortality rate ratios (RRs), Mississippi vs the US excluding Mississippi" | Readability |
| 6 | Results | "had lower incidence ... but not lower mortality (3.8 vs 3.4; RR, 1.12; 0.95–1.32)" | "incidence was lower ... but the mortality RR was 1.12 (0.95–1.32)" | Removes the implied comparison of mortality levels (no equivalence or excess claim); rates 3.8 vs 3.4 moved to the backup only, for space |
| 7 | Results | "The mortality RR excluding Mississippi was 0.83 ...; the ratio of RRs was 1.35 ..., and 1.34 ... for the whole US" | "Elsewhere in the US it was 0.83 ..., so the ratio of RRs was 1.35 ...; 1.34 ... versus the whole US" | Flow; leads to the primary contrast |
| 8 | Results | "The incidence ratio of RRs" | "The ratio of incidence RRs" | Consistent term |
| 9 | Results | "Late stage was more common in Black residents (73.1% vs 64.8% of all cases, including unstaged)" | "A larger share of Black than White cases were late stage (73.1% vs 64.8% of cases, unstaged included)" | Late stage described at the case level, not as a population rate |
| 10 | Results | "but not Louisiana's or Arkansas's (ratios, 1.12, 1.10; Holm P=.64)" | "Louisiana (1.12) and Arkansas (1.10) ratios were not significant (Holm P=.64)" | Nonsignificant comparisons are no longer worded as evidence of no difference |
| 11 | Conclusions | "exceeded the US RR; incidence RRs were similar. Ecological data cannot say why." | "exceeded the national RR. Causes cannot be inferred; stage, treatment, and access merit study." | Primary conclusion on the Mississippi vs national RR difference; drops "similar"; adds clinical next step without causal language |
| 12 | Conclusions | "the 2020 incidence dip, and approximate CIs" | "2020 COVID-19 disruption of diagnoses, and approximate confidence intervals" | O4 (COVID-19 clarified, space permitted); CI spelled out because the Methods definition was removed |
| 13 | Counts | 1,755 without labels / 1,800 with labels; 269 words | 1,727 / 1,772; 266 words | Margin: 73 characters without labels, 28 with labels (portal fields are separate boxes, so labels likely do not count; unverified) |

O3 (name single race in Methods) was not applied to the AAO-HNSF text for space; the Limitations name single-race mortality. It is applied in the backup Methods.

## Backup abstract (`reports/abstract-backup-mas-v3.md` to `reports/abstract-backup-mas-v4.md`)
| # | Section | Change | Reason |
|---|---|---|---|
| 1 | Title | Same title as AAO-HNSF v4 | R1 |
| 2 | Introduction | "A PubMed search found no population-based description of this pattern for Mississippi." became "We found no Mississippi-specific report of this pattern in a PubMed search (December 2026)." | O1 (search date stated, scoped claim) |
| 3 | Introduction | "We compared ..." became "We asked whether ... differs ..." | States the question |
| 4 | Methods | Primary-outcome wording matched to AAO-HNSF v4 | Consistency |
| 5 | Results | Same rewording as AAO-HNSF items 6, 7, 9, 10 (counts 595/1,852 and 227/420, rates and all CIs kept) | Same reasons |
| 6 | Conclusions | "while its incidence RR was similar to the national one" became "while the ratio of incidence RRs (0.99) was not significant"; added "Mississippi's own mortality RR was not significantly above 1." | No equivalence claim; no implied excess mortality within Mississippi |
| 7 | Conclusions | "cannot explain the difference" became "cannot identify causes" | Plainer |
| 8 | Limitations | Added "possible misclassification of race on death certificates" | O2 (CDC WONDER caveat, `raw/wonder/q1_states_precise.txt` lines 171–175) |
| 9 | Limitations | "the 2020 incidence dip" became "the 2020 COVID-19 disruption of cancer diagnoses" | O4 |
| 10 | Counts | 447 words became 479 (limit 250–500) | |

## Other files
| File | Change |
|---|---|
| `reports/hro-determination-request-v4.md` (new; v3 at `hro-determination-request-v3-draft.md` kept) | R3: data-access wording now says CDC WONDER requires a click-through agreement to its data use terms (v3 said "without login, application or data use agreement"); the WONDER suppression threshold is no longer stated as "0–9 deaths" and is marked [PENDING: verify]; "data use agreement" exclusion narrowed to negotiated or application-based agreements; abstract reference points to v4; outstanding fields listed at the end |
| `reports/mentor-briefing-v4.md` (new; v3-era draft kept) | R4: clinical-significance paragraph rewritten with estimates instead of "Black residents are not at lower mortality risk"; states no excess or equivalence is shown and that Louisiana and Arkansas nonsignificance is not evidence of no difference; adds title, venue, race misclassification limitation, single-year COVID-19 detail, senior-author [PENDING] |
| `reports/final_results_table_v4.md` (new) | Every abstract number with value, CI, P, Holm, Bonferroni-20, abstract wording and source file:line |
| `reports/aao-submission-fields-v4.md` (new) | Copy-ready portal fields; author, affiliation, disclosure, track and gap items [PENDING] |
| `reports/submission-readiness-checklist-v4.md` (new) | Readiness checklist updated with v4 status and §9 results |
| `../README.md` (paper README) | Next actions only |

## Revisions after the independent reviewer's final check (Jake's typed approval, 3:57 PM CT, December 12, 2026)

Source: `AAO-HNSF_v4_final_check.md` (reviewer; conditional pass; required F1–F5 plus Bonferroni wording). **No number changed.** The backup abstract is unchanged (479 words). Mortality rates 3.8 vs 3.4 stay out of the AAO abstract and stay in the backup, as Jake and the reviewer agreed.

| # | File | Change | Reason |
|---|---|---|---|
| F1 | `reports/aao-submission-fields-v4.md` | Regenerated the title and four sections from the final `abstract-aao-v4.md`; counts updated to 1,650 without headings / 1,695 with (were 1,710 / 1,755; Conclusions no longer said "approximate CIs" in the earlier version); added a byte-for-byte identity check | Fields file was stale against the abstract |
| F2 | `reports/abstract-aao-v4.md` Conclusions | "Mississippi's Black/White mortality RR exceeded the national RR." became "...exceeded the national RR but did not differ significantly from 1." | Gives the negative finding equal weight; avoids a reading of higher Black mortality within Mississippi |
| F2 | `reports/submission-readiness-checklist-v4.md` | The §9 "Venue instructions followed" row now says the Conclusions state the nonsignificant finding | The earlier claim was not true of v4 before F2 |
| F3 (E1) | AAO Results | Dropped "; 1.34 (1.13–1.59) versus the whole US" | Margin; sensitivity result stays in the backup |
| F3 (E2) | AAO Results | "A larger share of Black than White cases were late stage (73.1% vs 64.8% of cases, unstaged included), but the late-stage incidence rate was lower (RR, 0.69; 0.62–0.77)." became "Late stage made up 73.1% of Black and 64.8% of White cases (unstaged included), but the late-stage incidence RR was 0.69 (0.62–0.77)." | Margin; still at case level |
| F3 (E3) | AAO Conclusions | Dropped "stage, treatment, and access merit study" | Margin; clause stays in the backup and mentor briefing |
| F3 (E4) | AAO Conclusions | "approximate confidence intervals" became "approximate CIs" ("95% CI" appears in Results) | Margin |
| Bonferroni | AAO Methods | "This hierarchy was set after reviewing preliminary results (Bonferroni correction, 20 tests)." became "This hierarchy was set after preliminary results, which used a 20-test Bonferroni correction (Bonferroni-20)." | Defines Bonferroni-20 and makes the post-hoc hierarchy clear. The backup keeps its own full Methods wording, which already spells out Bonferroni-20 |
| F4 | `reports/hro-determination-request-v4.md` | "The information is openly available to anyone without restriction" became "The information is publicly available (CDC WONDER after a click-through acceptance of its data use terms)" | Consistent with the WONDER click-through wording |
| F5 | `reports/mentor-briefing-v4.md` | "is not below 1" became "is not significantly below 1" | The CI (0.95–1.32) includes values below 1 |
| - | `reports/final_results_table_v4.md` | Row for 1.34 marked backup only | Matches the AAO text |
| - | Counts | 1,727 without labels / 1,772 with (266 words) became 1,650 / 1,695 (256 words); title 14 words | Margin: 150 without labels, 105 with labels under 1,800 |
