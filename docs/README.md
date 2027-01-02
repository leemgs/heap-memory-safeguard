# heap-memory-safeguard docs

> Supporting documentation for the HMS manuscript (ACM TECS submission, `paper/`). Today it holds one reference audit that tells authors and reviewers whether all 21 references are real and correct — and where a cited paper may not fit the sentence that cites it.

![HMS reference audit dashboard: 21 of 21 references verified, 17 exact with no change, 4 fixed, 0 fabricated or retracted](figures/reference-audit-dashboard.svg)

<sub>📊 Reference-audit dashboard (<a href="figures/make_figures.py"><code>figures/make_figures.py</code></a>): KPIs quoted from the audit §1/§2; breakdowns 산출 from its §4/§6/§7 rows. Per-entry status: <a href="reference_audit_2026-12-31.md#status-board--every-entry-grouped-by-outcome">status board</a>.</sub>

## At a glance

| Item | Value | Source |
|---|---|---|
| Documents | **1** (reference audit) | this folder |
| Date covered | 2026-12-31 | file name / audit header |
| References checked | **21 / 21** verified | audit §1 |
| Fixed | **4** entries | audit §1, §3 |
| Fabricated · retracted | **0 · 0** | audit §1 |
| Status | ✅ records all verified · ⚠️ 7 citation-fit notes for the authors (산출) | audit §4, §7 |

## Structure map

```mermaid
flowchart LR
    BIB["paper/reference-data.bib<br/>21 entries"] --> AUD["docs/reference_audit_2026-12-31.md"]
    TEX["paper/main.tex + section files<br/>21 cite keys"] --> AUD
    AUD --> FIX["§3 corrections<br/>4 entries + texorpdfstring fix"]
    AUD --> SIDE["paper/README_TECS.md item 4<br/>marked resolved"]
    AUD --> NOTES["§6 discrepancies kept<br/>§7 citation-fit notes"]
    FIX --> BUILD["§5 tectonic rebuild<br/>paper/main.pdf, 22 pages"]
```

## Document catalog

| Document | What it contains | Date | Read it when |
|---|---|---|---|
| [reference_audit_2026-12-31.md](reference_audit_2026-12-31.md) | Live Crossref / OpenAlex / doi.org / IEEE Xplore check of all 21 references, before/after corrections, build verification, discrepancies resolved without change, citation-fit notes | 2026-12-31 | before submission or revision, or when a reviewer questions a citation |
| [figures/reference-audit-dashboard.svg](figures/reference-audit-dashboard.svg) | One-picture dashboard of the audit (KPI cards, outcome donut, outcome by journal, entries per verification source); regenerate with [`make_figures.py`](figures/make_figures.py) | 2027-01-02 | for a 10-second status check, or to reuse in slides |
| [`../paper/README_TECS.md`](../paper/README_TECS.md) | TECS submission notes; item 4 now points to the audit | — | for the wider submission checklist |

## Where to start

1. **Quick status** — the *At a glance* table and pie chart at the top of the audit.
2. **What changed** — §3 before/after table (year/volume/pages of `TC_10045641`, three titles).
3. **Needs a decision** — §7, whether each cited paper supports its sentence.
4. **Look up one reference** — expand the §4 table and search for the bib key.
5. **Check the build** — §5 gives the command, page count, hash and warnings.
