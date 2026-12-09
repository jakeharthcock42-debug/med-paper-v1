# Draft v4: Hearing Loss and Tinnitus Reframe, Age First (abstract only)

**Last updated**: 2026-12-08  
**Status**: draft-v4, written after Jake's typed "go v4" (2026-12-08, 8:12 PM CT). It keeps the draft-v3 cohort (UMMC patients with unspecified hearing loss, ICD-10 H91.90–H91.93, or tinnitus, H93.11–H93.19) and adds the race-within-age-band result (R-B5, README commit 9a24495). The age gradient is now the primary finding and race the secondary finding. **Waiting for Jake's review.** [`draft-v1.md`](draft-v1.md), [`draft-v2.md`](draft-v2.md) and [`draft-v3.md`](draft-v3.md) are unchanged. This file holds the abstract only; the full paper is not rewritten.  
**Target**: Mississippi Health Disparities Conference (Dec 11, 2026; word limit not posted), so the project standard applies: four headings, ≤500 words including section labels. Jake, not an agent, submits.

> **Numbers rule**: every number below comes from a logged result in [`README.md`](README.md) (rows in "Numbers and sources") or is derived from logged values, with the derivation shown in the table below. UMMC cells under 11 are never written. All estimates are crude and unadjusted.

---

## Title
Age and Race Differences in Documented Audiology or Otolaryngology Contact Among Patients With Unspecified Hearing Loss or Tinnitus at a Mississippi Academic Medical Center: A Cross-Sectional Study

---

## Abstract (conference draft, 2026-12-08; four headings; 498 words including section labels)

**Background:** National studies report lower use of hearing rehabilitation among Black than White adults with hearing loss. An earlier cohort of bilateral sensorineural hearing loss (ICD-10 H90.3) could not measure audiology contact, because that diagnosis requires an audiology evaluation, so we used unspecified hearing loss and tinnitus codes. The objective was to describe documented Audiology or Otolaryngology (ENT) contact at a Mississippi academic medical center by age, and whether the race difference remained in each age band.

**Methods:** This cross-sectional analysis used de-identified aggregate counts from the University of Mississippi Medical Center (UMMC) Research Data Warehouse (Patient Cohort Explorer) for encounters from January 2013 through September 2026. Warehouse dates are shifted. Patients with at least 1 diagnosis code for unspecified hearing loss (ICD-10 H91.90 to H91.93) or tinnitus (H93.11 to H93.19) were included, and each patient was counted once. The primary outcome was documented UMMC Audiology or ENT contact (at least 1 encounter in either department specialty). ENT alone and Audiology alone were secondary outcomes. Age was age at encounter (0 to 17, 18 to 64, and 65 years or older). Patients can appear in more than one band, so the bands overlap and were not tested. Race was the recorded first race. We calculated crude proportions, risk differences and prevalence ratios (PRs) with 95% CIs, and chi-square tests for race and sex, then compared Black and White patients descriptively in each age band, without age adjustment or a pooled estimate.

**Results:** Among 32,652 patients, 23,593 (72.3%) had documented Audiology or ENT contact. ENT contact occurred in 23,561 (72.2%) and Audiology contact in 1,716 (5.3%). Contact fell with age: 6,799/8,325 [81.7%] at 0 to 17 years, 10,550/17,129 [61.6%] at 18 to 64 years, and 8,014/14,477 [55.4%] at 65 years or older, a difference of 26.3 percentage points between the youngest and oldest bands. Contact was more frequent among Black than White patients (9,702/12,547 [77.3%] vs 12,449/18,218 [68.3%]; difference, 9.0 percentage points; 95% CI, 8.0–10.0; PR, 1.13; 95% CI, 1.12–1.15; P < .001). In each age band the difference was smaller but above zero: 83.4% vs 80.1% at 0 to 17 years (3.3 percentage points; 95% CI, 1.6–5.1), 62.5% vs 60.1% at 18 to 64 years (2.4; 95% CI, 0.9–3.9), and 58.7% vs 53.8% at 65 years or older (4.9; 95% CI, 3.1–6.6). Contact was also more frequent among female than male patients (12,483/16,582 [75.3%] vs 11,109/16,069 [69.1%]; PR, 1.09; 95% CI, 1.07–1.10).

**Conclusions:** In this cross-sectional study, documented UMMC Audiology or ENT contact was lower in older age bands. Black patients had more contact than White patients in each age band, by 2.4 to 4.9 percentage points, compared with 9.0 overall. These are descriptive comparisons in each band, not age-adjusted estimates. Other limitations are a single institution (care elsewhere is not captured), documented visits instead of referrals, a diagnosis code that may have been entered at the ENT visit itself, overlapping age bands, and no analysis of payer. Further study with age adjustment and referral-order data is warranted.

---

## Numbers used in the abstract (not part of the abstract)

Each count in the abstract is listed here with its README source. Percentages and intervals are crude and unadjusted. Displayed ratios and differences are rounded from the logged values.

| Abstract value | Logged value and README row |
|---|---|
| 32,652 patients, January 2013 through September 2026 | R-P6, 8-code study cohort; encounter date range 1/1/2013 to 9/30/2026 |
| 23,593 (72.3%) with Audiology or ENT contact | R-P7, primary outcome |
| ENT 23,561 (72.2%); Audiology 1,716 (5.3%) | R-P9 (ENT only); R-P8 (Audiology only) |
| Age 0–17: 6,799/8,325 (81.7%); 18–64: 10,550/17,129 (61.6%); 65+: 8,014/14,477 (55.4%) | R-B3 (bands overlap; age at encounter) |
| 26.3 percentage points between 0–17 and 65+ | Derived from R-B3: 81.670% − 55.357% = 26.313, shown as 26.3 (81.7 − 55.4 = 26.3 gives the same value) |
| 9,702/12,547 (77.3%) Black; 12,449/18,218 (68.3%) White | R-B1; R-S1 |
| Difference 9.0 pp (8.0–10.0) | R-S1, rounded from +8.99 (+7.99 to +9.98) |
| PR 1.13 (1.12–1.15), P < .001 | R-S1, rounded from 1.132 (1.116–1.147); chi² 297.98, p < 0.001 |
| 0–17 Black 3,226/3,869 (83.4%) vs White 2,915/3,641 (80.1%); difference 3.3 pp (1.6–5.1) | R-B5; RD +3.320 (+1.571 to +5.070), rounded to 1 decimal |
| 18–64 Black 4,635/7,411 (62.5%) vs White 5,328/8,863 (60.1%); difference 2.4 pp (0.9–3.9) | R-B5; RD +2.427 (+0.926 to +3.928), rounded to 1 decimal |
| 65+ Black 2,652/4,515 (58.7%) vs White 5,102/9,475 (53.8%); difference 4.9 pp (3.1–6.6) | R-B5; RD +4.891 (+3.139 to +6.643), rounded to 1 decimal |
| "2.4 to 4.9 percentage points" within band, compared with 9.0 overall | R-B5 (smallest and largest within-band RD) and R-S1 |
| 12,483/16,582 (75.3%) Female; 11,109/16,069 (69.1%) Male | R-B2; R-S1 |
| Female/Male PR 1.09 (1.07–1.10) | R-S1, rounded from 1.089 (1.074–1.104) |
| Reason for the move from H90.3 (diagnosis requires an audiology evaluation) | README "Proposed reframe (Spankovich, Dec 2026)", "Why (Jake, typed 2026-12-07)"; PROJECT-HANDOFF.md §3f. Jake's account of Dr. Spankovich's explanation, not a published source. |

---

## Checks run (2026-12-08)

**Abstract-voice** (unslop rules, the AI-tell word scan, author-style.md, style models). Edits to the draft-v3 base and to the first v4 text, old then new:
1. Title: "Racial Differences in Documented Audiology or Otolaryngology Contact" then "Age and Race Differences in Documented Audiology or Otolaryngology Contact" (age leads).
2. Objective: "to determine whether documented Audiology or Otolaryngology (ENT) contact ... differed by race, and to describe differences by sex and age" then "to describe documented Audiology or Otolaryngology (ENT) contact ... by age, and whether the race difference remained in each age band" (age leads; sex is reported in Results only).
3. Background, new sentence: "An earlier cohort of bilateral sensorineural hearing loss (ICD-10 H90.3) could not measure audiology contact, because that diagnosis requires an audiology evaluation, so we used unspecified hearing loss and tinnitus codes." (first draft: "An earlier analysis ... so the cohort was rebuilt on ..."; shortened for the word limit.)
4. "whether the Black–White difference remained" then "whether the race difference remained" (no en dash between group names).
5. "Within each age band the difference was smaller but remained above zero" then "In each age band the difference was smaller but above zero" ("within" is on the over-used word list).
6. "These are within-band descriptive comparisons" then "These are descriptive comparisons in each band" (same reason).
7. "This was not an age-adjusted model, and no pooled estimate was calculated." then "... then compared Black and White patients descriptively in each age band, without age adjustment or a pooled estimate." (one sentence, fewer words).
8. "Warehouse dates are shifted, so calendar dates are approximate." then "Warehouse dates are shifted." (word limit).
9. "defined as at least 1 encounter in either department specialty" then "(at least 1 encounter in either department specialty)"; and the v3 sentence "This measures documented visits, not referral orders, and it does not show which came first." was cut from Methods (word limit; Conclusions keep "documented visits instead of referrals" and the circularity limit).
10. Limitations: "a single institution with no data on care elsewhere" then "a single institution (care elsewhere is not captured)"; "no analysis of payer, which is recorded per encounter" then "no analysis of payer" (word limit).
The AI-tell word scan found none of the flagged words in the abstract ("within" appears only in this checks list and the table, not in the abstract). No numbers changed during voice edits. The only dashes are en dashes inside confidence-interval ranges; the prose has no em dashes. The word choices match author-style.md (plain verbs, no adjectives for magnitude, "documented" and never "referred", association language only).

**Abstract-number-check** (`--readme README.md --min-cell 11`, run against the README after the rows below were added): abstract word count 498 by whitespace split (the script prints 499 because it also counts the "---" separator lines), under the 500 limit. 10 percent checks recomputed correctly, no cell under 11, every count of 100 or more appears in the body table above, and every number has a Numbers and sources row. 0 failures. Before the rows were added the script reported 1 failure, NO SOURCE ROW 26.3. Three rows were added to the README table: the derived age difference 26.3 points (81.670% − 55.357% = 26.313), the rounded within-band risk differences with CIs, and the "2.4 to 4.9 vs 9.0" range statement. The script does not check the within-band percentages (the abstract gives no counts for them), so they were recomputed separately from the R-B5 counts: 83.4/80.1, 62.5/60.1 and 58.7/53.8, and RD and Wald CIs 3.3 (1.6–5.1), 2.4 (0.9–3.9), 4.9 (3.1–6.6), all matching the README. The count-in-body test passes because this file lists each count in the table above; it does not mean a full-text Results section exists.

**§9 checklist** (guides/abstract-writing-guide.md). Items that fail or need Jake:
1. Official instructions: the Mississippi Health Disparities word limit and rules are not posted, so the ≤500 project standard was used (498 words). Jake to check.
2. STROBE item 7 (confounding): handled only by a descriptive within-band comparison. No age-adjusted or pooled estimate exists, and the abstract says so.
3. Results lead with N, but the primary age finding has denominators and percentages only, with no CI or test, because the age bands overlap. The within-band race results give percentages and CIs but no counts (word limit); the counts are in the table above and the README.
4. "Every number also appears in the paper": FAIL. The full paper (draft-v1 and draft-v2) still describes the H90.3 cohort, so these numbers appear in no paper yet.
5. Background: the sentence on why the cohort moved from H90.3 rests on Jake's account of what Dr. Spankovich said (README "Why", handoff §3f), not a published source. The same account says audiology visits may have occurred at an outside hospital and been missed by PCE; the abstract does not mention that. Jake to confirm the wording.
6. Nobody has read the abstract aloud (ACP item); Jake, not an agent, submits.
7. The AI-use disclosure is Jake's decision (reminder below).
Items that pass: design in the title and body; setting, source and dates named; primary outcome defined; Results lead with N; no [PENDING] results; no cell under 11; conclusions use association language and state the main limits; abbreviations defined at first use (ICD-10 and CI are standard).

**AI-use disclosure reminder for Jake:** ICMJE, JAMA Network, COPE and WAME expect AI tools used to draft or edit text to be disclosed (in the acknowledgments or methods, per venue), while basic grammar or spelling checks usually don't count. Check the target venue's own policy. Whether and how to disclose is your call; nothing was added or removed in this file.

---

## Version history
- 2026-12-07: draft-v3 created after Jake's typed "go". Abstract only; race led.
- 2026-12-08: draft-v4 created after Jake's typed "go v4". Abstract only; age leads, race is secondary, race within age band (R-B5) added. draft-v1, draft-v2 and draft-v3 unchanged.
