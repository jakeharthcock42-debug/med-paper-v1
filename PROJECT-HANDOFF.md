# PROJECT HANDOFF — med-paper-v1

**Owner:** Jake Harthcock, medical student at University of Mississippi Medical Center (UMMC) 
**Date of handoff:** 26 November 2026 
**Purpose of this file:** Complete context dump so a new GrokBot (or any AI assistant) can immediately continue the project without prior conversation history.

---

## 1. Overall Goal

Jake wants to produce first-author abstracts and papers on **healthcare disparities in Mississippi**, suitable for local/regional conferences (UMMC Research Day, MAFP, ACP Mississippi chapter, etc.).

Key constraints and preferences:
- Use **existing data only** (no prospective collection).
- He has confirmed access to UMMC’s **Patient Cohort Explorer / Research Data Warehouse (RDW)** and can run any queries or exports needed.
- He cannot give the AI direct access to the RDW; he will run queries and paste aggregate results.
- He wants multiple potential papers managed cleanly as individual markdown files inside this repo, with draft → final versions (subfolders are preferred).

---

## 2. Repository Structure

**GitHub repo:** `jakeharthcock42-debug/med-paper-v1`

```
med-paper-v1/
├── README.md
├── data-sources.md                     ← living catalog of public + UMMC datasets
├── data-use-rules.md                   ← Cohort Explorer user-guide rules, with page cites
├── PROJECT-HANDOFF.md                  ← this file
├── guides/
│   ├── abstract-writing-guide.md       ← how-to for conference/journal abstracts (added 2026-11-27)
│   ├── abstract-style-models.md        ← style models and STROBE/JAMA/venue rules; drafting reference (added 2026-11-30)
│   └── abstract-review-2026-11-27.md   ← review of Papers 01–04 abstracts; fixes applied 2026-11-27
├── data/public/                        ← merged MS county public data + State Cancer Profiles extract (Papers 02–05)
├── scripts/public-data/                ← pipeline + analysis scripts for Papers 02–05
└── papers/
    ├── 02-oral-pharynx-cancer-disparities/     ← README, draft-v1, results/ (public data first pass done)
    ├── 06-medicare-audiology-ent-county/       ← scaffolded 2026-12-03: README, empty draft-v1; not started
    └── 01-hearing-loss-disparities/
        ├── README.md                   ← status, aims, hypotheses, next actions
        ├── draft-v1.md                 ← prior working manuscript
        ├── draft-v2.md                 ← current manuscript (formal citations; JAMA-style abstract approved 2026-11-30, 425 words; Tables 1–5; Appendix A revision log)
        ├── county-analysis.md          ← county-level public-data results (82 MS counties)
        ├── data/                       ← county files; r9_mh_*; hs1_sex_*; hs2_r3_analysis.py / hs2_r3_results.md
        ├── rdw-data-requests.md        ← prioritized list of UMMC Explorer numbers (R0, R1, R3–R5, R9, H-S1, H-S2 done)
        └── rdw-exploration-plan.md     ← original query plan (cohort/suppression superseded by banner)
```

Future papers should follow the same pattern:
```
papers/
  02-some-topic/
    README.md
    draft-v1.md
    final.md
```

---

**Numbers and sources (added 2026-11-30).** Each paper README under `papers/01`–`02` and `archive/03`–`05` (archived 2026-12-03) now has a `## Numbers and sources` table that maps every data number in the latest draft to a source already recorded in this repo, or marks the source `[PENDING]`. Draft files were not edited. Filling those `[PENDING]` sources is a next action on each README.

## 2b. Structure update (2026-12-03, Jake: yes in chat)

- **Active papers:** `papers/01-hearing-loss-disparities` and `papers/02-oral-pharynx-cancer-disparities`; the one-line status list is in [`ACTIVE-PAPERS.md`](ACTIVE-PAPERS.md). `papers/06-medicare-audiology-ent-county` is scaffolded but not yet active.
- **Archive:** `archive/03-primary-care-premature-mortality-gap`, `archive/04-maternal-infant-outcomes`, and `archive/05-screening-gaps-cancer-stage` hold the inactive papers. Nothing was deleted; files were moved with contents unchanged except that relative links inside the moved Markdown files now point to the new location. The move was made through the GitHub connector (add then remove), so file history stays under the old paths.
- Older sections below that mention `papers/03`, `papers/04`, or `papers/05` refer to the paths before this move.

## 3. Paper 01 — Hearing Loss Disparities (abstract done 2026-12-03, Jake; paper open for remaining items; active focus is now Papers 02 and 06)

### Working Title
Racial Disparities in Audiology Visits Among Patients With Documented Hearing Loss: A Cross-Sectional Study

### Core Research Question
Among UMMC patients with ICD-10 H90.3, are Black patients less likely than White patients to have ≥1 Audiology-department encounter, and does that gap persist after age stratification? Otolaryngology contact is described as the diagnostic setting, not as an access measure. County-level hearing-disability estimates provide ecological context only.

### Current Cohort Definition (as of 26 Nov 2026)
- **Primary code:** ICD-10 **H90.3** (Sensorineural hearing loss, bilateral)
- **N:** **15,612 patients**, 4,244,868 encounters, window 1/1/2013–9/30/2026 (R0, screenshot 2026-11-26)
- **Why only one code?** 
 H90.3 was chosen because it is the largest clean, clinically coherent single code. Earlier versions of this note said the Patient Cohort Explorer interface allows only one selection per filter box. **Corrected 2026-12-07:** the official UMMC CIA PCE training documents show that multi-select with Ctrl+click works in one box, with OR logic, and that `*` wildcards work.

Other codes explored earlier (recorded one code at a time):
- H90.5 ≈ 6,856
- H90.3 ≈ 15,612
- H90.0 ≈ 4,029

### Manuscript Status (`papers/01-hearing-loss-disparities/draft-v1.md`)
- Hypotheses tightened 2026-11-26 (Jake approved): one primary (H-U2, including persistence after age stratification); secondary H-S1, H-S2, H-S3; county associations are ecological context; ENT hypotheses H-U3/H-U4 retired after observing 96.74% Otolaryngology contact (revision log in `draft-v2.md` Appendix A).
- Conference abstract in `draft-v2.md` was approved by Jake 2026-11-30 in JAMA-style headings (425 words including section labels; follows [`guides/abstract-style-models.md`](guides/abstract-style-models.md)). The SGIM institution-identifier note was removed after Jake dropped SGIM. Tables 1–5 are populated for the completed UMMC pulls, including H-S1 (Table 4) and H-S2 / R3 (Table 5). Co-authors and affiliation are [PENDING] (Jake will handle).
- Formal literature citations are in `draft-v2.md` (2026-11-27; 12 PubMed-verified PMIDs plus the official RDW citation and public-data sources). Official RDW citation and human-protection boilerplate (UMMC CIA internal guidance, Jake 2026-11-27) are recorded; see the standard language in section 5 and [`data-use-rules.md`](data-use-rules.md).

### Status as of 2026-11-27
- **Data use**: Data use confirmed by Jake Harthcock 2026-11-26 per Cohort Explorer guide ([`data-use-rules.md`](data-use-rules.md)). Official citation: University of Mississippi Medical Center, Center for Informatics and Analytics (2020): Patient Cohort Explorer. figshare. Software. https://doi.org/10.6084/m9.figshare.12252737. Human-protection boilerplate (verbatim): “The data warehouse from which the information for this study is derived has been de-identified and date-shifted so that it does not include any protected health information (PHI). Pursuant to 45 CFR 46, use of this database does not meet the definition of human subjects’ research and does not require IRB review.” Displayed RDW calendar dates may not correspond to true calendar dates because the warehouse is date-shifted.
- **Suppression rule**: never record a UMMC RDW cell under 11 ("<11 (suppressed)"); app itself requires population >25 to view/export reports (guide p. 20). Public county data unaffected. The repo is public; committed UMMC aggregates are publicly readable.
- **Done (UMMC)**: R0 (N = 15,612; 4,244,868 encounters); R1 (FirstRace: White 8,597, Black 6,176, other/unknown 839); R4 Audiology (1,730/15,612, 11.08%; Black 630/6,176, 10.20% vs White 996/8,597, 11.59%; crude RR 0.880, 0.801–0.968, p = 0.008); R5 Otolaryngology 15,103/15,612 (96.74%), treated as a descriptive finding; R9 age-stratified Audiology (AgeKey = age at encounter). Mantel-Haenszel RR **0.812** (Greenland-Robins 95% CI 0.738–0.894; CMH p = 1.89e-5); sensitivity excluding 0–17: 0.810 (0.725–0.904). Details: `draft-v2.md` Table 3, `data/r9_mh_results.md`.
- **H-S1 (2026-11-27)**: sex-stratified Audiology (clicked counts; no age filter). Female 393/3,788 (10.37%) vs 532/4,368 (12.18%), RR 0.852 (0.753–0.963); Male 237/2,388 (9.92%) vs 464/4,229 (10.97%), RR 0.905 (0.780–1.049). Sex-stratified MH RR **0.873** (0.794–0.960; CMH p = 0.00485); homogeneity p = 0.53. H-S1 supported. Female all = 8,562 (other/unknown 406); Male all [PENDING] (not captured; not back-calculated; not required). Race-adjusted female vs male MH RR 1.085 (0.989–1.191). Details: `draft-v2.md` Table 4, `data/hs1_sex_results.md`.
- **R3 / H-S2 (2026-11-27)**: unfiltered RDW (no filters; clicked counts; window 1/1/2013–9/30/2026). All patients **1,658,574** (encounters **73,271,189**); Black **684,322** (41.26%; encounters 39,081,291); White **699,367** (42.17%; encounters 30,228,243); other/unknown combined **274,885** (16.57%; 1,658,574 − 684,322 − 699,367). Pie Unknown 6.04% and Other 2.73% are encounter shares, not used as patient counts. Crude ever-diagnosed H90.3 prevalence: Black 6,176/684,322 (0.902%) vs White 8,597/699,367 (1.229%); RR **0.734** (Katz 95% CI 0.711–0.758); RD −0.327 pp (−0.361 to −0.293); Pearson χ²(1) = 349.63, p = 5.11e-78. Cohort vs base share: Black 39.6% vs 41.26%; White 55.1% vs 42.17% (White over-representation partly the counterpart of other/unknown 5.4% vs 16.57%). H-S2 **supported (crude)**; not age-adjusted. Previously displayed 0.94%, 0.52%, 0.37%, and 5.79% of RDW figures confirmed. Details: `draft-v2.md` Table 5, `data/hs2_r3_results.md`.
- **Done (public)**: county analysis for all 82 MS counties (PLACES 2025, ACS 2020–2024, CHR&R 2025): rural 7.54% vs 6.91%, p = 1.5e-4; see `county-analysis.md`. These are ecological context, not confirmatory.
- **Pediatric window**: resolved 2026-11-26. With race cleared, H90.3 + AgeKey 0–17 + Audiology: Patients 401 (0.02%), Encounters 868, window 9/3/2015–9/30/2026. Coding spans 2015–2026; the 3/2026 header with race selected was a display artifact. The 0–17 band stays in the primary MH estimate.
- **Still [PENDING]**: R7 (State/County field usability / H-S3); R8 (diagnosis origin); Male all-patients count (not required for H-S1). Optional: age-stratified unfiltered RDW base counts for an age-adjusted H-S2 prevalence comparison. Formal literature citations are no longer pending (`draft-v2.md`). Official RDW citation and human-protection boilerplate are recorded (see section 5).

- **CI correction (2026-11-28)**: The Greenland-Robins variance of the log MH risk ratio was overstated. Age-stratified MH RR remains **0.812**; CI 0.711–0.928 → **0.738–0.894** (now consistent with CMH p = 1.89e-5). Sensitivity excluding 0–17: 0.810 (0.695–0.943 → **0.725–0.904**). Sex-stratified MH RR remains **0.873**; CI 0.765–0.997 → **0.794–0.960**. Race-adjusted female vs male MH RR remains 1.085; CI 0.952–1.237 → **0.989–1.191**. Per-stratum Katz CIs, CMH p, and Breslow-Day/Tarone p were already correct. A per-patient rerun with age at first H90.3 diagnosis is [OPEN] in `rdw-data-requests.md` (Explorer AgeKey is age at encounter; feasibility unconfirmed; awaiting Jake; no new counts).

### Immediate Next Steps
1. The Paper 01 JAMA-style abstract is approved. Prepare venue-specific cuts as needed for the six confirmed venues in [`papers/conference-targets.md`](papers/conference-targets.md) (commit 4396055; SGIM dropped). Soonest: Mississippi Health Disparities, Dec 11 (word limit not posted). Also needed: AAO-HNSF 1,800 characters (bookmarked, on hold until Jake asks); NRHA ≤500 words with no author identifiers; UMMC Research Day 250 words plus a 25-word summary; AMA 400 words. Then `final.md` for the chosen venue. Co-authors and affiliation are [PENDING] (Jake will handle).
2. Optional UMMC pulls: R8 (diagnosis origin), R7 field name, and age-stratified unfiltered RDW base counts.
3. [OPEN] Per-patient rerun with age at first H90.3 diagnosis (one band per patient), suggested via GUPPI 2026-11-28; Explorer AgeKey is age at encounter, so feasibility in Explorer is unconfirmed; awaiting Jake. Do not invent counts.
4. [STORED 2026-12-03] `papers/01-hearing-loss-disparities/sent-abstract-dec1.md` holds the abstract Jake shared in chat on 2026-12-01 (reformatted, words unchanged from his PDF). It is a stored copy only, with no submitted status recorded; the JAMA-style and four-heading drafts stay as reference versions. abstract-voice and number-check were not run on it (Jake: do not change any words).

---

## 3b. Papers 02–05 — public-data first pass (added 2026-11-26)

Each folder has `README.md` (question, aims, hypotheses with planned tests and first-pass status, sources with years, limits, next actions, **ready-to-run UMMC RDW add-on**), `draft-v1.md` (cited intro skeleton, methods, empty results tables), and `results/` (full first-pass output + small county CSV). All numbers come from public aggregates (82 MS counties); nothing is estimated; unknowns are [PENDING]. UMMC add-ons are cleared by Jake (2026-11-26); UMMC cells under 11 are suppressed.

| # | Topic | Strongest first-pass finding (public data) |
|---|-------|--------------------------------------------|
| 02 | Oral cavity & pharynx cancer by race/rurality (ENT-adjacent) | MS Black NH incidence 9.5 vs White NH 15.6 per 100k (RR 0.61) but mortality 3.7 vs 3.5 (RR 1.06); late stage 73.1% vs 64.8%. County rural vs metro: no difference (54 of 82 counties published) |
| 03 | PCP supply, poverty, and the Black–White gap in premature mortality | Black higher than White premature mortality in 71 of 80 counties (median 742 vs 601 per 100k); PCP supply not independently associated once child poverty is in the model |
| 04 | Maternal/infant outcomes (LBW, teen births, infant mortality) | Black LBW higher than White in 77 of 77 counties (median 17.9% vs 8.8%); gap uniform across county contexts |
| 05 | Cancer screening gaps and stage (Delta/rural) | CHR Medicare mammography lower in Delta counties (40% vs 44%, p = 0.003) and higher with PCP supply; mammography inversely related to late-stage breast cancer (rho −0.331) |

Recommended order: 02 or 04 for the cleanest abstract, 03 as a primary-care-audience paper, 05 as a follow-on (see each README). Pipeline: `scripts/public-data/README.md`.

## 3c. Papers 02–05 — DECISION: public data only; draft-v1 abstracts written (2026-11-27)

**Decision (Jake, 2026-11-27):** Papers 02–05 are completed using **only publicly available data**; no UMMC/RDW pulls, because Jake is the bottleneck. Paper 01 continues with Jake separately. The UMMC add-on request lists from 3b are no longer requested; each paper README now has a **"Deferred / not used (UMMC RDW)"** section recording what was dropped and why. (They can be revived later if Jake chooses.)

Added public sources (see `data-sources.md` Tier 1d): HRSA AHRF 2024–2025 (OB-GYN, obstetric hospitals, midwives, preterm births, dentists, PCP, HPSA); CDC PLACES 2023 release (BRFSS 2020; dental visit, teeth lost, CRC screening, mammography); NCHS NVSR 73(5) infant mortality 2022; MSDH Child Death Review 2025; March of Dimes PeriStats preterm by race; NCHS VSRR 35. CDC WONDER state/county data are not available by API (national-only per CDC) and were not scripted; MSTAHRS is interactive and was not scripted (both optional manual follow-ups).

| # | Paper | Headline (public data) | Novelty (PubMed 2026-11-27) |
|---|-------|------------------------|------------------------------|
| 02 | Oral cavity & pharynx cancer by race/rurality | Black NH incidence 9.5 vs White 15.6/100k (RR 0.61) but mortality 3.7 vs 3.5 (RR 1.06), late stage 73.1% vs 64.8%; fewer dentists per 10k tracks higher late-stage share (rho −0.51, n = 34) | Moderate: no MS-specific oral cancer disparity paper found |
| 04 | Birth outcomes and obstetric access | Black LBW > White in 77/77 counties (median 17.9% vs 8.8%); 67% of counties have no obstetric hospital (37.5% of births); no adjusted association with preterm/LBW | Moderate: no county-level MS obstetric access analysis found |
| 03 | PCP supply and Black–White premature mortality | Black > White premature mortality in 71/80 counties (742 vs 601); PCP/10k −10.0 (−17.0, −2.9) for White vs +3.6 (−6.1, 13.3) for Black | **Partial overlap**: Lee 2026 (Prev Chronic Dis) covers MS county YPLL trends |
| 05 | Screening and stage (breast, CRC) | MS vs US CRC mortality 17.5 vs 12.7; Black/White breast mortality RR 1.43; county screening not associated with late stage after adjustment; PCP supply is | **Weak / low novelty**; several MS CRC and breast papers exist **Merged into 02 on 2026-11-27** (see 3d) |

Each paper folder now has `README.md` (re-scoped aims, hypotheses with results, sources with data years, limits, Deferred section), `draft-v1.md` (conference-style abstract, intro, methods, results tables, discussion outline, verified references), and `results/` (including `*b_results.md`). All abstracts are draft-v1 for Jake's review. Official RDW citation and human-protection boilerplate are recorded (section 5; Papers 02–04 use public data only and would use the same language if an RDW add-on is later revived).

## 3d. Merge of Paper 05 into Paper 02; abstract word-limit standard (2026-11-27)
- **Project standard (Jake, 2026-11-27): conference abstracts are ≤500 words including section labels** (previously 300). This applies to all papers; existing abstracts (all ≤300) are within it and may be expanded up to 500 without adding unsourced numbers.
- **Merge (Jake decision, 2026-11-27):** Paper 05 (screening and stage) is folded into Paper 02 as a cancer-disparities pair: Part A oral cavity & pharynx; Part B breast and colorectal (hypotheses B1–B7). `papers/05-screening-gaps-cancer-stage/` is kept for provenance and marked "Merged into 02". Combined paper: `papers/02-oral-pharynx-cancer-disparities/` (README with merged aims, hypotheses, sources, limits, Deferred section; `draft-v1.md` with merged abstract, 358 words incl. labels).
- Headline (public data): Black vs White NH oral cavity/pharynx incidence 9.5 vs 15.6/100k, mortality 3.7 vs 3.5, late stage 73.1% vs 64.8%; breast mortality 29.5 vs 20.7 (RR 1.43), CRC 21.8 vs 15.8 (RR 1.38) with Medicare mammography 42% vs 41%; county dentist and PCP supply track late-stage share (rho −0.51 and −0.45; n = 34); screening not associated with breast late-stage after adjustment (secondary finding).
- Still [PENDING]: live-SCP re-check before submission; optional manual MSTAHRS/USCS/BRFSS pulls. Official RDW citation and human-protection boilerplate are recorded in section 5 (not required for these public-data-only papers unless an RDW add-on is later used).

## 3e. Paper 02 abstract redraft (2026-12-03, Jake approved in chat)
- `papers/02-oral-pharynx-cancer-disparities/draft-v1.md`: abstract redrafted in four run-in headings (Background, Methods, Results, Conclusions) with Paper 01's Dec 1 sent abstract as the voice model; title is the retitled framing, "Racial and Geographic Disparities in Oral, Pharynx, and Screenable Cancers in Mississippi: A Public-Data Ecological Analysis." Background carries the Introduction's "why it matters" story and ends with the primary aim (Part A, oral cavity and pharynx cancer) and the second aim (Part B, breast and colorectal cancer). 479 words including labels (475 without), under the 500-word project cap. Intro, Methods, results tables, Discussion outline and references are unchanged; one revision-log entry added. No new numbers; no analysis numbers changed.
- Checks run: abstract-voice (unslop plus `guides/author-style.md` and `guides/abstract-style-models.md`), abstract-number-check (one false alarm: the unit "10,000", which the body writes as "10k"), and the §9 checklist in `guides/abstract-writing-guide.md`. Open §9 items are listed in the Paper 02 README Next actions: venue not chosen (instructions and limit unknown; the abstract is about 3,189 characters, over AAO-HNSF's 1,800), no case counts or CIs for some Results contrasts, and no mentor or co-author read-aloud. Also still [PENDING]: IRB/RDW confirmation, the Mississippi smoking and rural-share citation in the Introduction, and the PubMed title-search log.
- Next: Jake reviews the redrafted abstract, chooses a venue, and decides on AI-use disclosure (ICMJE, JAMA Network, COPE and WAME expect AI tools used to draft or edit text to be disclosed per venue policy). Jake submits; agents do not.

## 3e-2. Paper 02 draft-v2 (2026-12-12, Jake: "Lets move forward with abstrac 02")
- `papers/02-oral-pharynx-cancer-disparities/draft-v2.md` is the current draft; `draft-v1.md` is unchanged. Abstract: 478 words including labels (title 16 words), four headings, voice pass and number check (`--min-cell 11`, 0 failures) done. New in v2: case counts and approximate 95% CIs for the late-stage contrast (about 435 of 595 vs 1,200 of 1,850; ratio 1.13, 1.06–1.20), the dentist rho (−0.74 to −0.19), and the Medicare mammography Black–White county difference (1.0, −1.0 to 2.0); the existing weighted metro–nonmetro CI is in the abstract. Cut to fit: Mississippi vs US mortality, the rural-share clause, the gastrointestinal clause, and p values (all still in the body).
- Introduction [PENDING] filled from the 2020 Census (53.7% rural) and CDC BRFSS 2023 (15.6% current smoking, 95% CI 14.1–17.2). PubMed title searches re-run 2026-12-12 and logged; the original 2026-11-27 query strings remain unsaved. SCP re-checked live 2026-12-12: no differences.
- Venue recommendation (not chosen by Jake): NRHA Annual Rural Health Conference, New Orleans, May 18–21, 2027; deadline Jan 15, 2027; 500 words including title. Runner-up AcademyHealth ARM 2027 (Jan 12, 2027; different headings). Details in the Paper 02 README Next actions and `papers/conference-targets.md`.
- Open: venue choice and submission (Jake), mentor read-aloud, IRB/RDW confirmation [PENDING], co-authors/funding/COI, AI-use disclosure decision (Jake), whether to cite Sarkar 2025 (PMID 39857974), and the stale `../05-screening-gaps-cancer-stage/` path in draft Results (now under `archive/`).
- New files: `scripts/public-data/p02_abstract_cis.py`, `scripts/public-data/pubmed_log_p02.py`, `results/p02_abstract_cis.md`, `results/p02_pubmed_search_log.md`, `results/p02_scp_live_check.md`.

## 3e-3. Paper 02 reframe: the oral cancer paradox (draft-v3, 2026-12-12, Jake: "Go with the oral cancer paradox")
- Jake was not sold on the two-part research question, so Paper 02 is reframed on one question: Black non-Hispanic Mississippians are diagnosed with oral cavity and pharynx cancer about 40% less often than White non-Hispanic Mississippians (incidence RR 0.61) but die of it at the same rate (mortality RR 1.06). Why? `papers/02-oral-pharynx-cancer-disparities/draft-v3.md` is the current draft; draft-v1 and draft-v2 are unchanged.
- Title: "Lower Incidence but Similar Mortality for Oral Cavity and Pharynx Cancer in Black Mississippians: An Ecological Analysis" (17 words). Abstract: 456 words including labels (473 with the title; 476 with NRHA's poster tag; limit ≤500). Results order: incidence vs mortality (with five-year case and death counts), M:I (0.39 vs 0.22; men 0.44 vs 0.24), late stage (73.1% vs 64.8%; ratio 1.13, 1.06–1.20), dentist rho −0.51 (−0.74 to −0.19) and PCP rho −0.45 (−0.70 to −0.12) vs late-stage share (34 counties), nonmetro vs metro incidence.
- Dropped from the abstract: all of Part B (breast and colorectal cancer, Medicare mammography), the Delta/screening framing, and the rural-share and smoking numbers (still in the Introduction). Part B tables and text are kept unchanged in draft-v3 Section 5 as a companion; no results files were deleted. No new data sources; new derived values are in `results/p02_abstract_cis.md` (sections 1b and 2b; script `scripts/public-data/p02_abstract_cis.py`).
- Checks: abstract-voice pass, abstract-number-check (`--min-cell 11`, 0 failures), §9 checklist (results in the Paper 02 README Next actions). Open: M:I has no confidence interval [PENDING] (none in the repo; descriptive only); venue choice and submission (Jake; NRHA recommended, due Jan 15, 2027); mentor read-aloud; IRB/RDW confirmation [PENDING]; co-authors, funding, COI; AI-use disclosure decision (Jake); whether Part B stays in this paper or becomes a companion paper; stale `../05-screening-gaps-cancer-stage/` path in draft Section 5.

## 3f. Paper 01 proposed reframe (Spankovich, Dec 2026; added 2026-12-07)

- Jake (typed 2026-12-07) reported that Dr. Spankovich said everyone with an H90.3 diagnosis has had an audiology appointment (required for the diagnosis), that those encounters may have happened at an outside hospital and been missed by PCE, and suggested looking at unspecified hearing loss and tinnitus as a chief complaint and at differences among populations in referral patterns.
- The plan is in [`papers/01-hearing-loss-disparities/README.md`](papers/01-hearing-loss-disparities/README.md), section "Proposed reframe (Spankovich, Dec 2026)": starting group = H91.90–H91.93 / H93.11–H93.19 codes (CMS ICD-10-CM files, FY2026/FY2027); primary outcome = documented UMMC Audiology or Otolaryngology contact (Audiology and Otolaryngology selected together with Ctrl+click in Department Specialty on Data Filters, so each patient counts once); secondary outcomes = Audiology alone and ENT alone (decision, Jake typed 2026-12-07: the combined primary is closest to Dr. Spankovich's framing; co-author Jacob observed that Audiology visits appear to be logged under Otolaryngology, consistent with R-P2, R-P3 and R-D1); comparison groups = race (Black vs White, as in the prior analysis), sex, age band, insurance. Scope is "documented at UMMC"; without event ordering the estimate is co-occurrence. Chief complaint and referral-order fields: Jake's Field Name Search check (Dec 7 2026) found a chief complaint field but no referral field. Official PCE docs (Dec 2026): dates are shifted per patient with the same shift for all of one patient's dates, and data outside PCE's scope can be requested through a REDCap honest-broker request.
- Jake clarified on 2026-12-07 that his hold-off on Black vs White applies to new paper ideas only, not to this reframe.
- First next step: Explorer check, reframe step 1 (patients with H91.90), run by Jake. The prior H90.3 analysis and all drafts are unchanged. No new numbers.
- **Decision (2026-12-07, lead finding; Jake typed, 10:05 PM CT: "lets go with your suggestions"):** the abstract leads with the race finding (Black vs White, R-B1/R-S1), with sex (R-B2) and age (R-B3) as supporting results and insurance (R-B4) descriptive only; age-stratified race in PCE (Black and White × 0–17, 18–64, 65+, denominator and numerator, 12 counts) is planned as R-B5, all counts [PENDING]; **R-B5 is ON HOLD** (Jake typed 2026-12-07, 10:07 PM CT: "Actually, let's hold off on running race within each age band for now."), no counts collected; next step is the abstract redraft leading with the crude race finding, with sex and age as supporting results and the possible age effect stated as a limitation, waiting on Jake's go-ahead to rewrite the draft prose.
- **Update (Jake typed "go", 2026-12-07, 10:09 PM CT):** the reframed abstract is written as `papers/01-hearing-loss-disparities/draft-v3.md` (new file; v1 and v2 unchanged; voice and number checks run); next step is Jake's review.
- **Update (2026-12-08): R-B5 (race within age band) is DONE.** Jake lifted the hold (typed 2026-12-08: "lets run that race by age check") and ran all 12 counts. Crude Black vs White primary-outcome contact by age band: 0–17 83.4% vs 80.1% (RD +3.3 pts, Wald 95% CI +1.6 to +5.1; PR 1.041, 1.019 to 1.064); 18–64 62.5% vs 60.1% (RD +2.4, +0.9 to +3.9; PR 1.040, 1.015 to 1.066); 65+ 58.7% vs 53.8% (RD +4.9, +3.1 to +6.6; PR 1.091, 1.058 to 1.125). The crude gap (+8.99 pp, R-S1) is smaller within every band but stays positive. Bands overlap (AgeKey is age at encounter); no pooled age-adjusted estimate. Next: Jake decides whether draft-v3 should report it (prose changes need his typed go-ahead).

- **Update (Jake typed "go v4", 2026-12-08, 8:12 PM CT):** the abstract is rewritten as `papers/01-hearing-loss-disparities/draft-v4.md` (new file; v1, v2 and v3 unchanged; abstract only). The age gradient in documented Audiology or ENT contact is the primary finding (R-B3: 81.7%, 61.6%, 55.4%; 26.3-point difference between 0–17 and 65+, derived), race is secondary (crude +9.0 pts, then the R-B5 within-band result, +2.4 to +4.9 pts, stated as descriptive and not age-adjusted), and sex is brief. Background says the earlier H90.3 cohort could not measure audiology contact because the diagnosis requires an audiology evaluation (Jake's account of Dr. Spankovich, §3f above). Voice and number checks were run; next step is Jake's review.

---

## 4. Key Technical Constraints Discovered

**Patient Cohort Explorer (Qlik-based) limitations:**
- **Corrected 2026-12-07 (official UMMC CIA PCE training documents, shared by Jake):** multiple selections in one filter box work (hold Ctrl and click; click-and-drag for sequential items; or type a search and press Enter to select all matches). Multiple selections in one field use Boolean OR. `*` wildcards also work (for example `H91.9*`). The earlier note that only one item could be selected per box, and that a new value replaced the old one, is superseded.
- Different boxes still combine (AND).
- The earlier single-code decision (H90.3 rather than the full H90 range) rested on the superseded one-selection note. The recorded H90.3 analysis is unchanged.
- Cell suppression: record nothing under 11 for UMMC data ("<11 (suppressed)"); see status above.

When guiding Jake through the tool, give very concrete, sequential click-by-click instructions and ask him to report exact numbers or screenshots after each major step.

---

## 5. Important Data Sources

Full living catalog is in `data-sources.md`. Key ones currently in play:

- **UMMC Patient Cohort Explorer / RDW** (primary clinical data) — user runs all queries.

**Standard citation and human-protection boilerplate for any future RDW-based paper** (UMMC Center for Informatics and Analytics internal guidance, provided by Jake Harthcock 2026-11-27; also in [`data-use-rules.md`](data-use-rules.md) §2 addendum). Use this citation and quote the boilerplate verbatim when a human-protection statement is required:

University of Mississippi Medical Center, Center for Informatics and Analytics (2020): Patient Cohort Explorer. figshare. Software. https://doi.org/10.6084/m9.figshare.12252737

> The data warehouse from which the information for this study is derived has been de-identified and date-shifted so that it does not include any protected health information (PHI). Pursuant to 45 CFR 46, use of this database does not meet the definition of human subjects’ research and does not require IRB review.

Because the warehouse is date-shifted, displayed calendar dates and windows may not correspond to true calendar dates. The official PCE date-shifting one-pager (shared by Jake 2026-12-07) states that the same random shift applies to all of one patient's dates, so within-patient intervals and order are preserved; any data refresh re-applies the shift. For data outside PCE's scope (for example referral orders), the PCE user guide points to a REDCap data request, which gets a priority number from an Honest Broker/Analyst.
- CDC PLACES (county-level model-based hearing disability estimates; 2025 release pulled)
- County Health Rankings & Roadmaps
- American Community Survey disability tables (ACS 5-year 2020–2024 bulk files pulled; Census API needs a key)
- MSTAHRS (Mississippi vital statistics)
- State Cancer Profiles (for potential future papers)

---

## 6. Working Style Notes for Future GrokBots

- Jake is a busy medical student → keep instructions extremely concrete and sequential.
- Prefer updating the actual markdown files in the repo rather than only chatting.
- When he says “proceed”, advance the current paper or improve structure.
- He is happy to run RDW queries and paste aggregate counts/percentages.
- Maintain clean versioning: `draft-v1.md` → `draft-v2.md` (Paper 01 draft-v2 is done; abstract approved 2026-11-30) → `final.md` for the chosen confirmed venue.
- Multiple papers should each live in their own numbered subfolder under `/papers`.

---

## 7. Current Priority (as of 2026-11-27)

**Paper 06 (scaffolded 2026-12-03 at Jake's request): Medicare Audiology and ENT Services by County** ([`papers/06-medicare-audiology-ent-county/README.md`](papers/06-medicare-audiology-ent-county/README.md)); scaffolded, not started; provisional analysis plan written 2026-12-03 (README; revise after the CMS file check). Next actions: find the CMS public file, confirm county granularity, then Jake's review of the plan. Active focus (Jake, 2026-12-03): Paper 02 (abstract redrafted 2026-12-03, see section 3e; next step is Jake's review of it and choice of venue) and Paper 06. Paper 01's abstract is done (Jake, 2026-12-03); the paper stays open for venue-specific cuts, `final.md`, co-authors and affiliation [PENDING], the ICD-10-CM wording question, and the abstract-format choice.

**Highest priority:** Paper 01 **draft-v2 is done** (formal literature citations verified; JAMA-style abstract approved by Jake 2026-11-30, 425 words; follows [`guides/abstract-style-models.md`](guides/abstract-style-models.md)). Official RDW citation and human-protection boilerplate are recorded (section 5). Next: venue-specific cuts for the six confirmed venues in [`papers/conference-targets.md`](papers/conference-targets.md) (commit 4396055; SGIM dropped); soonest is Mississippi Health Disparities (Dec 11; word limit not posted). Co-authors and affiliation are [PENDING] (Jake will handle). Optional remaining UMMC pulls: R8, R7, age-stratified base counts. **Bookmarked, on hold (Jake 2026-11-27):** AAO-HNSF 1,800-character short version of Paper 01 (deadline Dec 16, 2026).

Secondary priorities:
- Each paper README now has a **Numbers and sources** table (added 2026-11-30). Filling `[PENDING]` sources is an open next action; drafts were not changed.
- Keep `data-sources.md` and this handoff file updated.
- Jake has not yet picked which of Papers 02–05 to start next (02, then 04, was recommended).
- Papers 02–04 draft-v1 abstracts (public data only) were prose-revised 2026-11-28 so Background carries each Introduction’s “why it matters” story (451, 351, and 350 words; Paper 02 was redrafted again on 2026-12-03 at 479 words, see section 3e; prior review fixes retained) and are ready for Jake's review (priority 02, 04; 03 has a novelty overlap; 05 is merged into 02 as a cancer pair; abstract limit is ≤500 words). See sections 3c and 3d and [`guides/abstract-review-2026-11-27.md`](guides/abstract-review-2026-11-27.md).
- Conference abstract deadlines: see [`papers/conference-targets.md`](papers/conference-targets.md). Jake confirmed six venues on 2026-11-30 (commit 4396055): Mississippi Health Disparities, AAO-HNSF, NRHA, UMMC Research Day, MAFP Spring Fling, and AMA Research Challenge. SGIM was dropped.
- Abstract-writing references: [`guides/abstract-style-models.md`](guides/abstract-style-models.md) is the drafting reference for future abstracts (Jake, 2026-11-30); also see [`guides/abstract-writing-guide.md`](guides/abstract-writing-guide.md).

---

## 8. Conference targets (added 2026-11-27)

A living table of late-2026 and 2027 abstract deadlines, with sources, is in [`papers/conference-targets.md`](papers/conference-targets.md). Researched 2026-11-27 and updated 2026-11-30 when Jake confirmed six venues (commit 4396055): Mississippi Health Disparities (Dec 11; word limit not posted), AAO-HNSF, NRHA, UMMC Research Day, MAFP Spring Fling, and AMA Research Challenge. SGIM was dropped. Dates that were not posted are labeled as such; no dates were invented.

---

## 9. Abstract writing guide (added 2026-11-27)

The drafting reference for future abstracts is [`guides/abstract-style-models.md`](guides/abstract-style-models.md) (added 2026-11-30, commit e691d6d; Jake approved committing it and using it in place of the ChatGPT rewrite). It includes four model abstracts (Lupez, Zakaria, Samuel, Nieman), the STROBE conference-abstract checklist, Andrade 2011, and JAMA format rules. A section-by-section how-to remains in [`guides/abstract-writing-guide.md`](guides/abstract-writing-guide.md). It covers title, structured sections, vignette format, number reporting, observational and ecological language, style, venue limits (including the project standard of ≤500 words including section labels), a pre-submission checklist, and a skeleton template. Sources are listed in that file; they are reporting-guideline and how-to references, not datasets, so they were not added to `data-sources.md`. Recheck each venue’s official page before submission. Jake submits; agents do not. A 2026-11-27 review of the abstracts against the writing guide is in [`guides/abstract-review-2026-11-27.md`](guides/abstract-review-2026-11-27.md). Jake approved applying the fixes the same day. On 2026-11-28 the abstracts were prose-revised so Background carries each manuscript Introduction’s “why it matters” story, without leaving the guide: Papers 02–04 `draft-v1.md` (451, 351, and 350 words). Prior review fixes were retained; no new numbers were introduced. On 2026-11-30 Jake approved a JAMA-style revision of the Paper 01 abstract in `draft-v2.md` (425 words including section labels). SGIM was dropped from the venue list, and the SGIM institution-identifier note was removed from the abstract. **Bookmarked, on hold (Jake 2026-11-27):** AAO-HNSF 1,800-character short version of Paper 01 (deadline Dec 16, 2026).

---

**End of handoff.** 
Any new GrokBot should treat this file + the existing files in the repository as the complete current state of the project and continue directly from the “Immediate Next Steps” listed above.
