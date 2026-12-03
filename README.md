# med-paper-v1

Mississippi county-level / UMMC health disparities research project (medical student abstracts & papers).

## Structure

```
med-paper-v1/
├── README.md                 # this file
├── data-sources.md           # living catalog of public + UMMC datasets
├── guides/                   # reusable how-to documents
│   ├── abstract-writing-guide.md
│   ├── abstract-style-models.md
│   └── abstract-review-2026-11-27.md
├── data/public/              # merged MS county public data + State Cancer Profiles extract
├── scripts/public-data/      # pipeline + analysis scripts (Papers 02–05)
└── papers/                   # one subfolder per potential paper
    ├── 01-hearing-loss-disparities/
    │   ├── README.md         # status, aims, notes
    │   ├── draft-v1.md       # working draft
    │   └── final.md          # (when ready)
    ├── 02-oral-pharynx-cancer-disparities/   # README, draft-v1, results/
    ├── 06-medicare-audiology-ent-county/     # scaffolded, not active
    └── (future papers...)
archive/                      # inactive papers (moved 2026-12-03)
    ├── 03-primary-care-premature-mortality-gap/
    ├── 04-maternal-infant-outcomes/
    └── 05-screening-gaps-cancer-stage/
```

See [`ACTIVE-PAPERS.md`](ACTIVE-PAPERS.md) for the current list of active papers.

## Active papers

| # | Working title | Status | Folder |
|---|---------------|--------|--------|
| 01 | Hearing loss disparities (UMMC + county context) | **draft-v2 done; JAMA-style abstract approved 2026-11-30 (425 words)** | [papers/01-hearing-loss-disparities](papers/01-hearing-loss-disparities) |
| 02 | Oral cavity & pharynx, breast, and colorectal cancer disparities by race and rurality (merged with former 05) | **Public-data only; analysis complete; merged draft-v1 abstract, redrafted 2026-12-03 in four headings (479 words)** | [papers/02-oral-pharynx-cancer-disparities](papers/02-oral-pharynx-cancer-disparities) |
| 03 | Primary care supply, poverty, Black–White gap in premature mortality | **Archived 2026-12-03. Public-data only; analysis complete; draft-v1 abstract, revised 2026-11-28 (351 words); partial novelty overlap (Lee 2026)** | [papers/03-primary-care-premature-mortality-gap](archive/03-primary-care-premature-mortality-gap) |
| 04 | Maternal/infant outcomes (LBW, teen births, infant mortality) | **Archived 2026-12-03. Public-data only; analysis complete; draft-v1 abstract, revised 2026-11-28 (350 words)** | [papers/04-maternal-infant-outcomes](archive/04-maternal-infant-outcomes) |
| 05 | Cancer screening gaps and stage (Delta/rural) | **Archived 2026-12-03. Merged into 02 on 2026-11-27 (Jake decision); folder kept for provenance** | [papers/05-screening-gaps-cancer-stage](archive/05-screening-gaps-cancer-stage) |

**Decision (2026-11-27):** Papers 02–05 use public data only (no UMMC/RDW pulls); Paper 01 continues with UMMC data. See `PROJECT-HANDOFF.md` section 3c.

**Abstract limit (project standard, 2026-11-27): ≤500 words including section labels.** Paper 05 was merged into Paper 02 as a cancer-disparities pair (see `PROJECT-HANDOFF.md` section 3d). The drafting reference for future abstracts is [`guides/abstract-style-models.md`](guides/abstract-style-models.md); also see [`guides/abstract-writing-guide.md`](guides/abstract-writing-guide.md). Papers 02–04 abstracts were revised against [`guides/abstract-review-2026-11-27.md`](guides/abstract-review-2026-11-27.md) and prose-revised 2026-11-28 so Background carries each Introduction’s “why it matters” story (451, 351, and 350 words). The Paper 01 abstract was approved by Jake 2026-11-30 in JAMA-style headings (425 words). Jake confirmed six venues in [`papers/conference-targets.md`](papers/conference-targets.md) (commit 4396055; SGIM dropped); soonest is Mississippi Health Disparities (Dec 11; word limit not posted). **Bookmarked, on hold (Jake 2026-11-27):** AAO-HNSF 1,800-character short version of Paper 01 (deadline Dec 16, 2026).

## Key shared resources

- **[data-sources.md](data-sources.md)** — Datasets (CHR, MSTAHRS, PLACES, State Cancer Profiles, RDW, etc.) with access notes and ENT relevance.
- **[guides/abstract-style-models.md](guides/abstract-style-models.md)** — Style models, STROBE conference-abstract checklist, and venue rules; drafting reference for future abstracts (Jake, 2026-11-30).
- **[guides/abstract-writing-guide.md](guides/abstract-writing-guide.md)** — Section-by-section how-to for conference and journal abstracts.
- **[guides/abstract-review-2026-11-27.md](guides/abstract-review-2026-11-27.md)** — Review of Papers 01–04 abstracts; fixes applied 2026-11-27.
- **[papers/conference-targets.md](papers/conference-targets.md)** — Confirmed venues and deadlines (updated 2026-11-30).
