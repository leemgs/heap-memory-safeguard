# Heap Memory Safeguard (HMS) reference audit — 2026-12-31 (live, 100% of references)

> **What this page gives you:** a live check of all 21 references in the HMS manuscript (`paper/reference-data.bib` → `paper/main.pdf`) — every record real and verified, 4 metadata fixes with evidence, and a separate list of citation-fit questions for the authors.

## At a glance

| Metric | Value | Source |
|---|---|---|
| 📚 References checked | **21 / 21 (100%)** (all `@article`) | §1 Audit summary |
| ✅ Real, existing, matching records | **21** | §1 |
| ✅ Verified exact, no change | **17** (산출) (9 plain + 8 with a style note) | counted from §4 rows |
| 🛠️ Fixed | **4** entries (1 metadata completed, 3 titles) | §1, §3 |
| ❌ Fabricated · retracted | **0 · 0** | §1 |
| 🔗 DOIs / URLs added | **0** (all 21 already resolve) | §1 |
| 📄 Rebuilt PDF | **22** pages (unchanged), 0 errors, BibTeX warnings 1 → 0 | §1, §5 |
| 🔍 Discrepancies examined, kept unchanged | **6** (산출) | counted from §6 rows |
| ⚠️ Author-decision notes (citation fit) | **7** (산출) | counted from §7 list |

> [!NOTE]
> Values marked (산출) were counted directly from this file's own rows (§4, §6 tables; §7 list); every other value is quoted from §1–§5. Audit date 2026-12-31 (KST).

### Verification outcome by category

```mermaid
pie showData title Outcome of the 21 references (counted from §4 rows)
    "Verified exact" : 9
    "Verified exact - with style note" : 8
    "Fixed - metadata completed" : 1
    "Fixed - title corrected" : 3
```

### Sources used per entry

```mermaid
xychart-beta
    title "Entries checked per verification source (from §2 table)"
    x-axis [ "Crossref REST", "OpenAlex", "doi.org", "IEEE Xplore / CSDL" ]
    y-axis "Entries" 0 --> 22
    bar [21, 21, 21, 9]
```

### How the audit was run

```mermaid
flowchart LR
    A["21 entries<br/>paper/reference-data.bib"] --> B["Crossref REST<br/>IEEE-deposited metadata"]
    B --> C["OpenAlex<br/>independent cross-check"]
    C --> D["doi.org HEAD<br/>302 to IEEE Xplore"]
    D --> E["IEEE Xplore / CSDL pages<br/>contested fields"]
    E --> F{"Confirmed error?"}
    F -- "4 entries" --> G["§3 corrections"]
    F -- "6 observations" --> H["§6 resolved without change"]
    G --> I["Rebuild with tectonic<br/>22 pages, body text identical"]
    H --> I
    I --> J["§7 citation-fit notes<br/>for the authors"]
```

> [!WARNING]
> §7 is not about record accuracy: it lists 7 places where the cited paper may not support the sentence it is attached to (e.g. `TC_10045641` cited 11 times as a runtime GC technique). These were deliberately not edited and need an author decision.

> [!TIP]
> The full 21-row verification table in §4 is folded — expand it, or search for the bib key.

---


**Paper**: ACM TECS (`acmart`, `acmsmall`, review) submission manuscript, "Heap Memory Safeguard for Garbage Collection and Memory Management on Mobile Devices" (`paper/main.tex` + `001_title.tex` … `085_conclusion.tex`).
**Repository**: `leemgs/heap-memory-safeguard`, branch `main` (pre-audit HEAD `e06ffc948ee3e0e575d54522c54112b455b3aed0`).
**Bibliography audited**: `paper/reference-data.bib` — the only bibliography used by `paper/main.tex` via `\bibliography{reference-data}` (no `\bibitem` lists or appendix references exist in any `.tex` file).
**Audit date**: 2026-12-31 (KST), against live Crossref / OpenAlex / doi.org / IEEE Xplore / Computer Society records.

## 1. Audit summary

| Item | Result |
|---|---|
| Bibliography entries | **21** (all `@article`, numbered `[1]`–`[21]` in the PDF) |
| References live-verified | **21 / 21 (100%)** |
| Real, existing, matching records | **21** |
| Fabricated / hallucinated / nonexistent / misattributed | **0** |
| Retracted (Crossref `update-to`: none; OpenAlex `is_retracted = false` for all 21) | **0** |
| Confirmed errors corrected | **4 entries** — `TC_10045641` (year 2025→2026, missing volume/number added, pages 1–14→1276–1290), `TCE_Wang2025_CloudEdge` (title truncated), `TCE_Xu2025_ARVR` (subtitle missing), `TCE_Kim2018_QoS` (title hyphenation "System-Level"→"System Level") |
| DOIs / URLs added | **0** — all 21 entries already carried a verified `https://doi.org/…` URL that resolves (HTTP 302) to its IEEE Xplore document |
| `\cite`–bibliography sync | 21 unique cite keys ↔ 21 entries; **0** undefined citations, **0** uncited entries, **0** duplicate keys/titles/DOIs/URLs |
| BibTeX warnings | **1 → 0** (`Warning--no number and no volume in TC_10045641` is resolved by adding the verified vol. 75, no. 4, pp. 1276–1290, 2026) |
| Build-compatibility markup fix | **1** (`paper/065_evaluation.tex` line 50: `\texorpdfstring` around the Greek math in the `\subsection` heading — rendered heading unchanged; see §5) |
| PDF rebuilt | Yes — `paper/main.pdf`, **22 pages** (unchanged), 4,329,793 bytes, SHA-256 `bd8a57b02fecbc21b29509b325314716a161a32a3dd7e631e3d45378f4124a8c` |
| Build checks | 0 LaTeX errors · 0 undefined citations/references · 0 `??` / `[?]` in PDF · 0 BibTeX warnings · body text (p.1 – start of References) byte-identical to the pre-fix build · 21 references rendered on pp. 21–22 |

The bibliography was already in good standing: every entry is a genuine IEEE journal article, every DOI resolves to the matching IEEE Xplore document, and no entry is retracted. This pass re-verified all 21 entries against live primary records instead of relying on the earlier note in `paper/README_TECS.md`, and corrected four metadata defects (one incomplete early-access record that BibTeX warned about, two truncated titles, one hyphenation difference).

## 2. Method and sources

For every entry the fields **title, authors (family and given names, order), year, journal, volume, issue, pages, DOI/URL** were compared with the entry's publisher record. Duplicate titles/DOIs/URLs and retraction markers were scanned.

| Verification source | Entries | Details compared |
|---|---:|---|
| Crossref REST — `https://api.crossref.org/works/<doi>` (IEEE-deposited metadata) | 21 | title, author given/family order, container-title, volume, issue, page, issued/print/online dates, DOI, type, `update-to`, `relation` |
| OpenAlex — `https://api.openalex.org/works/https://doi.org/<doi>` (independent cross-check) | 21 | title, author list, `is_retracted`, biblio (volume/issue/first_page/last_page), publication date, host venue |
| `doi.org` resolution — `HEAD https://doi.org/<doi>` | 21 | all 302 → `ieeexplore.ieee.org/document/<doc-id>/` |
| IEEE Xplore / Computer Society (`computer.org/csdl`) pages and `web_search` | 9 | full published title incl. subtitle, issue/volume/pages, publication date, author spelling for the contested fields (`TC_10045641`, `TCE_Wang2025_CloudEdge`, `TCE_Xu2025_ARVR`, `TCE_Kim2018_QoS`, `TCE_Lim2013_VMP`, `TC_10851391`) |

Author check result: all 21 author lists match Crossref in family name, given-name initials and order (several entries intentionally use initials in the `.bib`, e.g. `Goswami, P.`, `Lim, G.`, `Shin, I.` — these match the full names on the publisher record and were left in the existing style).

Working files (not committed): `/workspace/scratch/ref_audit_heap-memory-safeguard/` — `verify.py`, `verify.json`, raw cached API responses in `cache/`, build logs `build_final.log`, baseline build `build0/`.

## 3. Corrections applied (before → after)

| Bib key (ref #) | Field | Before | After | Evidence |
|---|---|---|---|---|
| `TC_10045641` ([1], Swarm) | `year` | `2025` | `2026` | Crossref `10.1109/TC.2025.3647947`: issued 2026-04; IEEE Xplore doc 11313797 "Published in: IEEE Transactions on Computers (Volume: 75, Issue: 4, April 2026)", "Date of Publication: 23 December 2025"; IEEE Computer Society CSDL: "Apr. 2026, pp. 1276-1290, vol. 75"; OpenAlex W7116836033 (biblio 75/4/1276–1290) |
| `TC_10045641` ([1], Swarm) | `volume` / `number` | *(absent — BibTeX warning)* | `75` / `4` | same records as above; fixes `Warning--no number and no volume in TC_10045641` |
| `TC_10045641` ([1], Swarm) | `pages` | `1--14` (early-access pagination) | `1276--1290` | IEEE Xplore "Page(s): 1276 - 1290" (issue pagination) |
| `TCE_Wang2025_CloudEdge` ([17]) | `title` | `A Lightweight Cloud-Edge Collaborative Intelligence Inference Framework with Runtime Dynamic Optimization` | `A Lightweight Cloud-Edge Collaborative Intelligence Inference Framework with Runtime Dynamic Optimization for Resource-Constrained Consumer Electronics` | Crossref `10.1109/TCE.2025.3564777` and OpenAlex W4409883181 (both carry the full title); IEEE Xplore doc 10978062 title |
| `TCE_Xu2025_ARVR` ([19]) | `title` | `Advanced Energy Optimization and Management Solutions for Enhanced AR/VR Performance in Consumer Electronics` | `Advanced Energy Optimization and Management Solutions for Enhanced AR/VR Performance in Consumer Electronics: Leveraging AI and Smart Grid Technologies` | Crossref `10.1109/TCE.2025.3580283`, OpenAlex W4412353290, IEEE Xplore doc 11078453 title (subtitle after the colon) |
| `TCE_Kim2018_QoS` ([9]) | `title` | `Dynamic Transaction Management for System-Level Quality-of-Service in Mobile APs` | `Dynamic Transaction Management for System Level Quality-of-Service in Mobile APs` | Crossref `10.1109/TCE.2018.2843287` and IEEE Xplore doc 8370737: "…for System Level Quality-of-Service in Mobile APs" (no hyphen) |

Title capitalization of the publisher ("…With Runtime Dynamic Optimization") was kept in the `.bib`'s existing title-case style (`with`, consistent with the other entries). No author, journal, volume/issue/pages of the other 19 entries required a change; no DOI/URL needed to be added or replaced.

**Mirror/side-effect edits (not bibliographic data):**
- `paper/065_evaluation.tex` line 50 — `\subsection{Parameter Sensitivity ($\alpha$, $\theta_1$, $\theta_2$)}` → `\subsection{Parameter Sensitivity (\texorpdfstring{$\alpha$}{alpha}, \texorpdfstring{$\theta_1$}{theta1}, \texorpdfstring{$\theta_2$}{theta2})}`. This is the only change needed to make the manuscript compile with `/workspace/.tools/tectonic` (the acmart 2019-class + current LaTeX kernel halts with `Improper alphabetic constant` when Greek letters appear inside a `\subsection` heading that hyperref also writes to the PDF bookmarks; `$H_u$` on `050_design_implement.tex:176` already compiles). The printed heading is unchanged; only the PDF bookmark text becomes `(alpha, theta1, theta2)`.
- `paper/README_TECS.md` item 4 — updated from "One incomplete reference… Add those fields" to note the item is resolved (2026-12-31) and point to this report.
- `paper/main.pdf` — rebuilt with tectonic (previous copy was built 2026-07-17 with pdfTeX/Overleaf from the pre-fix sources).

No experimental number, claim, citation placement or unrelated prose was touched. The body text of the PDF before the References section is identical to a pre-fix rebuild (verified by text diff), and the page count is unchanged (22).

## 4. Complete verification table (all 21 references)

<details>
<summary>Full verification table — all 21 references, one row per reference</summary>


Every row was verified live on 2026-12-31. "verified (exact)" = title, authors, year, journal, volume/issue, pages and DOI/URL all match the cited record. IEEE doc = target of the `doi.org` 302 redirect (`ieeexplore.ieee.org/document/<id>/`). All OpenAlex records report `is_retracted = false`; Crossref returns no `update-to`/retraction relation for any DOI.

| # | Bib key | Type | Venue (year) | Verification source & ID | Link | Status |
|---|---|---|---|---|---|---|
| 1 | `TC_10045641` | article | IEEE Trans. Comput. 75(4), 2026, 1276–1290 | Crossref `10.1109/TC.2025.3647947` + IEEE doc 11313797 + CSDL `computer.org/csdl/journal/tc/2026/04/11313797` + OpenAlex W7116836033 | https://doi.org/10.1109/TC.2025.3647947 | verified — metadata completed/fixed (year, vol., no., pages) |
| 2 | `TC_10851391` | article | IEEE Trans. Comput.-Aided Des. Integr. Circuits Syst. 44(8), 2025, 2925–2938 | Crossref `10.1109/TCAD.2025.3533300` + IEEE doc 10851391 + OpenAlex W4406754195 | https://doi.org/10.1109/TCAD.2025.3533300 | verified (exact) |
| 3 | `TC_10564838` | article | IEEE Trans. Comput. 73(9), 2024, 2290–2304 | Crossref `10.1109/TC.2024.3416683` + IEEE doc 10564838 + OpenAlex W4399800878 | https://doi.org/10.1109/TC.2024.3416683 | verified (exact) |
| 4 | `TPDS_4620111` | article | IEEE Trans. Parallel Distrib. Syst. 20(8), 2009, 1173–1187 | Crossref `10.1109/TPDS.2008.167` + IEEE doc 4620111 + OpenAlex W2137140687 | https://doi.org/10.1109/TPDS.2008.167 | verified (exact; full author names in `.bib` agree with IEEE/OpenAlex) |
| 5 | `TCE_Goswami2024_ResourceAlloc` | article | IEEE Trans. Consum. Electron. 70(3), 2024, 5895–5902 | Crossref `10.1109/TCE.2024.3414124` + IEEE doc 10556773 + OpenAlex W4399620010 | https://doi.org/10.1109/TCE.2024.3414124 | verified (exact; initials in `.bib`) |
| 6 | `TC_9252863` | article | IEEE Trans. Comput. 71(1), 2022, 53–68 | Crossref `10.1109/TC.2020.3036686` + IEEE doc 9252863 + OpenAlex W3109760540 | https://doi.org/10.1109/TC.2020.3036686 | verified (exact) |
| 7 | `TCE_Hwang2012_CompressedSwap` | article | IEEE Trans. Consum. Electron. 58(3), 2012, 834–840 | Crossref `10.1109/TCE.2012.6311325` + IEEE doc 6311325 + OpenAlex W2053000817 | https://doi.org/10.1109/TCE.2012.6311325 | verified (exact; initials in `.bib`) |
| 8 | `TC_10492614` | article | IEEE Trans. Comput. 73(7), 2024, 1866–1874 | Crossref `10.1109/TC.2024.3385279` + IEEE doc 10492614 + OpenAlex W4394595899 | https://doi.org/10.1109/TC.2024.3385279 | verified (exact) |
| 9 | `TCE_Kim2018_QoS` | article | IEEE Trans. Consum. Electron. 64(2), 2018, 204–212 | Crossref `10.1109/TCE.2018.2843287` + IEEE doc 8370737 + OpenAlex W2806826903 | https://doi.org/10.1109/TCE.2018.2843287 | verified — title hyphen fixed ("System Level") |
| 10 | `TC_10320372` | article | IEEE Trans. Circuits Syst. II 71(3), 2024, 1626–1631 | Crossref `10.1109/TCSII.2023.3333851` + IEEE doc 10320372 + OpenAlex W4388755585 | https://doi.org/10.1109/TCSII.2023.3333851 | verified (exact) |
| 11 | `TC_10713235` | article | IEEE Trans. Comput. 74(3), 2025, 1025–1039 | Crossref `10.1109/TC.2024.3477981` + IEEE doc 10713235 + OpenAlex W4403296896 | https://doi.org/10.1109/TC.2024.3477981 | verified (exact; Crossref title carries HTML bold tags around the "NPC" initials only) |
| 12 | `TC_9140304` | article | IEEE Trans. Comput. 70(9), 2021, 1350–1362 | Crossref `10.1109/TC.2020.3009124` + IEEE doc 9140304 + OpenAlex W3043298207 | https://doi.org/10.1109/TC.2020.3009124 | verified (exact) |
| 13 | `TCE_Lim2013_VMP` | article | IEEE Trans. Consum. Electron. 59(4), 2013, 786–794 | Crossref `10.1109/TCE.2013.6689690` + IEEE doc 6689690 + OpenAlex W2048240658 | https://doi.org/10.1109/TCE.2013.6689690 | verified (exact; 3rd author IEEE "Young Ik Eom" = `Eom, Y. I.`) |
| 14 | `TC_11313797` | article | IEEE Trans. Comput. 61(11), 2012, 1611–1623 | Crossref `10.1109/TC.2011.193` + IEEE doc 6035683 + OpenAlex W2039455301 | https://doi.org/10.1109/TC.2011.193 | verified (exact) |
| 15 | `TCE_Protogeros2025_FL` | article | IEEE Trans. Consum. Electron. 71(4), 2025, 9768–9779 | Crossref `10.1109/TCE.2025.3617645` + IEEE doc 11192516 + OpenAlex W4414798926 | https://doi.org/10.1109/TCE.2025.3617645 | verified (exact; initials in `.bib`) |
| 16 | `TCE_Shin2010_FTL` | article | IEEE Trans. Consum. Electron. 56(4), 2010, 2344–2349 | Crossref `10.1109/TCE.2010.5681110` + IEEE doc 5681110 + OpenAlex W2141904497 | https://doi.org/10.1109/TCE.2010.5681110 | verified (exact; initials in `.bib`) |
| 17 | `TCE_Wang2025_CloudEdge` | article | IEEE Trans. Consum. Electron. 71(2), 2025, 6041–6054 | Crossref `10.1109/TCE.2025.3564777` + IEEE doc 10978062 + OpenAlex W4409883181 | https://doi.org/10.1109/TCE.2025.3564777 | verified — truncated title completed |
| 18 | `TC_aidnn` | article | IEEE Trans. Mobile Comput. 23(9), 2024, 8935–8950 | Crossref `10.1109/TMC.2024.3355764` + IEEE doc 10403957 + OpenAlex W4390968835 | https://doi.org/10.1109/TMC.2024.3355764 | verified (exact) |
| 19 | `TCE_Xu2025_ARVR` | article | IEEE Trans. Consum. Electron. 71(4), 2025, 11150–11157 | Crossref `10.1109/TCE.2025.3580283` + IEEE doc 11078453 + OpenAlex W4412353290 | https://doi.org/10.1109/TCE.2025.3580283 | verified — subtitle restored |
| 20 | `TCE_Yan2019_FileAwareGC` | article | IEEE Trans. Consum. Electron. 65(1), 2019, 73–79 | Crossref `10.1109/TCE.2018.2885102` + IEEE doc 8561154 + OpenAlex W2904527294 | https://doi.org/10.1109/TCE.2018.2885102 | verified (exact; initials in `.bib`) |
| 21 | `TC_9513533` | article | IEEE Trans. Comput. 66(7), 2017, 1188–1199 | Crossref `10.1109/TC.2017.2664838` + IEEE doc 7843601 + OpenAlex W2586080536 | https://doi.org/10.1109/TC.2017.2664838 | verified (exact) |

Reference list rendering (PDF pp. 21–22): `[1]`–`[21]` in the order above, every entry with a live `https://doi.org/…` link.

</details>


## 5. Build verification

- Command (matches `paper/README_TECS.md` / root `README.md`): `cd paper && /workspace/.tools/tectonic -X compile main.tex` (tectonic runs BibTeX on `main.aux` automatically; no `.github/workflows` or paper build Makefile exists in the repo — `paper/tools/Makefile` only builds the C trigger variants).
- The pre-fix source did **not** compile with tectonic: `error: ./065_evaluation.tex:50: Improper alphabetic constant` (Greek math in an acmart `\subsection` heading with hyperref bookmarks). Fixed with `\texorpdfstring` (see §3); no other LaTeX errors remain.
- Result: `paper/main.pdf` — **22 pages**, 4,329,793 bytes, SHA-256 `bd8a57b02fecbc21b29509b325314716a161a32a3dd7e631e3d45378f4124a8c`.
- BibTeX: 0 warnings after the `TC_10045641` fix (previously 1: "no number and no volume").
- LaTeX: 0 errors; 0 undefined citations; 0 undefined references; 0 `??`/`[?]` in the extracted PDF text; 21/21 references present.
- Body text (pp. 1–20, up to "References") is identical to a pre-fix build; the only textual differences are in the reference list (`[1]`, `[9]`, `[17]`, `[19]`).
- Pre-existing non-fatal layout warnings (unchanged, not introduced by this pass): 3 Overfull `\hbox` (≤ 8.6 pt) and several Underfull `\vbox` messages; acmart `\vspace` and "Some images may lack descriptions" warnings.
- Tectonic prints `warning: internal consistency problem when checking if main.bbl changed / TeX rerun seems needed, but stopping at 6 passes`; this also happens on the untouched baseline build and the `.xdv` output is stable from pass 3 onward (885,144 bytes xdv on passes 3–6), so it does not indicate instability of the PDF.
- `paper/main_TECS.pdf` (22 pages, built 2026-07-11 with pdfTeX, pre-dates the 2026-07-17 reference finalisation) is a legacy duplicate from the initial repository import; it is not produced by the documented build and was left untouched. `paper/main.pdf` is the active manuscript PDF.

## 6. Discrepancies examined and resolved without change

| Entry | Observation | Resolution |
|---|---|---|
| `TC_10851391` | OpenAlex lists the first author as "Yao-Qiu Deng", while Crossref (IEEE deposit) lists "Yin Deng"; IEEE Xplore citation snippets and the authors' Hunan University group publication list give "Yin Deng". | Kept `Deng, Yin` (matches the IEEE record and the authors' own page). |
| `TCE_Lim2013_VMP` | Crossref gives the 3rd author as "Young Eom"; IEEE Xplore / arXiv / SKKU record: "Young Ik Eom". | `.bib` entry `Eom, Y. I.` is correct; unchanged. |
| `TPDS_4620111`, `TCE_Goswami2024_ResourceAlloc`, `TCE_Hwang2012_CompressedSwap`, `TCE_Yan2019_FileAwareGC`, `TCE_Protogeros2025_FL`, `TCE_Wang2025_CloudEdge`, `TCE_Xu2025_ARVR`, `TCE_Shin2010_FTL`, `TCE_Kim2018_QoS` | `.bib` uses initials for given names; Crossref/OpenAlex give full names (e.g. Pratik Goswami, Jeaho Hwang, Hua Yan, Ioannis Protogeros, Chenlu Wang, Wei Xu, Ilhoon Shin, Joongbaik Kim / Yong Ho Song). All initials match. | Left in the existing initials style (bibliographic content correct). |
| `TC_10713235` | Crossref title contains `<b>N</b>on-Conflicting <b>P</b>rocessing-in-Memory <b>C</b>ontroller` (publisher highlights the NPC initials). | Plain title is correct; unchanged. |
| `TC_10045641` | DOI is `10.1109/TC.2025.3647947` (2025 early-access DOI) but the issue of record is April 2026. | Cited with its final issue data (2026, 75(4), 1276–1290); online-first date 2025-12-23 noted here. |
| Bib keys `TC_10045641` / `TC_11313797` | The keys are IEEE document-style labels; `TC_11313797` is the IEEE doc number of the Swarm paper ([1]) and `TC_10045641` has no relation to the Swarm doc number (11313797). | Internal labels only; not renamed (would touch every `\cite` site). |

## 7. Author-decision notes (outside the reference-metadata scope; nothing changed)

These concern **whether the cited paper supports the sentence it is attached to**, not the accuracy of the bibliographic record, so they were not edited (the pass was scoped to references only). They are listed for the authors to decide:

1. **`TC_10045641` — Swarm (CXL memory disaggregation, data-centre logical memory disaggregation).** Cited 11 times in `020_introduction.tex`, `040_background.tex`, `045_motivation_observation.tex`, `050_design_implement.tex`, `067_case_study.tex`, `070_related_work.tex` as a *runtime-level adaptive garbage-collection* technique (e.g. "Runtime-only GC [1, 20]", "adaptive garbage collection techniques [1, 20]"). Swarm is not a GC paper; a GC/ART reference (e.g. Packer `TC_11313797` or a Dalvik/ART paper) would fit those sentences. This is the most visible citation–claim mismatch.
2. **`TC_10320372` — Kim & Yoo, "An Overview of Computing-in-Memory Circuits with DRAM and NVM".** Cited as "hardware tagging (MTE)" in Table 10 and as "a prediction-based inter-tier resource management scheme" (`067_case_study.tex`, `070_related_work.tex`); the paper is a CIM circuits survey, not an MTE or inter-tier predictor.
3. **`TC_10713235` — Lee et al., "NPC: Non-Conflicting Processing-in-Memory Controller in DDR".** Used as the `Hardware tagging (MTE)` row of Table 10 and for AR/VR workload pressure (`067_case_study.tex`); the paper is a DDR PIM controller.
4. **`TCE_Protogeros2025_FL` (federated learning for on-device intelligence), `TCE_Xu2025_ARVR` (AR/VR energy optimization with BERT), `TCE_Goswami2024_ResourceAlloc` (resource allocation in smart consumer-electronics device networks), `TCE_Wang2025_CloudEdge` (cloud-edge inference framework).** Several sentences attach them to memory-management claims (e.g. "Mobile device research also suggests that memory management is crucial… [15]", "examples of AI commonly used in home appliances [17, 19]", "testing methodology of existing home appliances [5]"); these papers support the on-device-AI/consumer-electronics statements but not the memory-management claims directly.
5. **`TPDS_4620111` (lock-free memory reclamation via reference counting) and `TCE_Shin2010_FTL` (flash translation layer).** Cited in `067_case_study.tex` for "storage and wear management strategies… OS-integrated control"; the first is a concurrent-data-structure reclamation paper, the second an FTL indexing paper — topical fit is partial.
6. **`TCE_Yan2019_FileAwareGC` (NAND-flash GC).** Cited as "runtime-only GC"/"adaptive garbage collection" ([1, 20]); it is flash file-system GC rather than runtime heap GC.
7. **`TC_9140304` (Zweilous general memory-management framework), `TC_9252863` (adaptive page migration with huge pages), `TCE_Hwang2012_CompressedSwap`, `TC_10851391` (ZramPool), `TC_9513533` (transparent OS/apps compression), `TCE_Lim2013_VMP` (virtual memory partitioning), `TC_11313797` (Packer parallel GC), `TC_aidnn` (SwapNet), `TC_10492614` (Hybrid-Memcached), `TC_10564838` (auto-snapshot PMEM mmap I/O), `TCE_Kim2018_QoS` (system-level QoS for mobile APs).** Thematic fit is plausible for most of these (compression/swap/page-migration/GC), but `TC_10492614`, `TC_10564838` and `TCE_Kim2018_QoS` are cited in places about smartphone memory pressure, hybrid Java-native stacks and camera pipelines that their abstracts do not address directly.
