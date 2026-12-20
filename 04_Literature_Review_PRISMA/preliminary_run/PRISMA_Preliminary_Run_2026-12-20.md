# PRISMA 2020 — Preliminary search run (2026-12-20)

**Status:** preliminary run on the open search indexes of each database, made to test the search strings and to give the flow diagram real counts per database. It does not replace the final search. The final search runs the full strings in the native interface of each database, adds Scopus and Web of Science (licensed, through the UNMSM library access), exports to Zotero and is screened by two reviewers (κ reported).

## 1. Search strategy of this run

| ID | Concept block | Query (English; Spanish for SciELO) |
|---|---|---|
| Q1 | AI routing and classification of citizen complaints in government | complaint classification routing government machine learning / LLM — SciELO: *clasificación de denuncias ciudadanas inteligencia artificial administración pública* |
| Q2 | Legal RAG and the law in force (temporal validity) | retrieval-augmented generation legal norms temporal validity law in force — SciELO: *inteligencia artificial normativa jurídica recuperación de información vigencia de normas* |
| Q3 | AI for environmental complaints and enforcement | environmental complaints enforcement machine learning regulatory inspection — SciELO: *denuncias ambientales fiscalización ambiental minería inteligencia artificial* |
| Q4 | LLM multi-agent systems in public administration, with human oversight | LLM multi-agent system public administration government services human-in-the-loop — SciELO: *agentes inteligentes sistema multiagente gestión pública trámites ciudadanos* |

The first 10 records of each query in each database were logged (4 queries × 6 databases × 10 = 240 records). Every record, its URL, the decision and the reason are in `search_log.csv`.

Screening of titles and abstracts used the protocol criteria (I1–I3, E1–E4) plus three formal checks: publication window 2018–2026, record is a single study (not a proceedings volume, author profile, search page or blog), and fit with the review question (routing, follow-up, law-in-force handling, environmental enforcement or public-sector agents). Excluded records that are useful context (for example the Chilean environmental complaints portal, the OEFA complaint-transfer study and the multi-agent evaluation frameworks) are marked "background" in the log; they are cited in the problem statement or the evaluation design but are not part of the synthesis.

## 2. Counts per database

| Database | Identified | Duplicates removed | Screened | Excluded | Retained for full text |
|---|---:|---:|---:|---:|---:|
| IEEE Xplore | 40 | 1 | 39 | 22 | 17 |
| ACM Digital Library | 40 | 3 | 37 | 17 | 20 |
| ACL Anthology | 40 | 4 | 36 | 22 | 14 |
| ScienceDirect | 40 | 2 | 38 | 16 | 22 |
| arXiv | 40 | 15 | 25 | 15 | 10 |
| SciELO | 40 | 7 | 33 | 33 | 0 |
| Scopus | pending (licensed) | – | – | – | – |
| Web of Science | pending (licensed) | – | – | – | – |
| **Total** | **240** | **32** | **208** | **125** | **83** |

Retained per query and database:

| Database | Q1 | Q2 | Q3 | Q4 | Total |
|---|---:|---:|---:|---:|---:|
| IEEE Xplore | 5 | 9 | 0 | 3 | 17 |
| ACM DL | 8 | 7 | 1 | 4 | 20 |
| ACL Anthology | 4 | 7 | 3 | 0 | 14 |
| ScienceDirect | 8 | 6 | 2 | 6 | 22 |
| arXiv | 2 | 3 | 3 | 2 | 10 |
| SciELO | 0 | 0 | 0 | 0 | 0 |
| **Total** | **27** | **32** | **9** | **15** | **83** |

Duplicates are versions of the same record (PDF and landing page, arXiv versions), records found again by a later query, and records found in two databases (EKLI-Attention, CitySolution, the CAFO land-application paper).

Reasons for exclusion (n = 125): no evaluation, E1 (52); outside the review question (47); published before 2018 (14); non-text data only, E3 (7); not a single study (5).

SciELO returned no eligible record in any block: its Spanish-language results were essays, normative analyses and reviews without an evaluated system. Q3 shows the same gap from another side: most environmental-enforcement studies use satellite imagery or econometrics, and only 9 evaluate a text-based system. Both results support the gap stated in the protocol.

## 3. PRISMA 2020 flow diagram

```mermaid
flowchart TD
    subgraph ID[Identification]
        A1["IEEE Xplore (n = 40)"]
        A2["ACM DL (n = 40)"]
        A3["ACL Anthology (n = 40)"]
        A4["ScienceDirect (n = 40)"]
        A5["arXiv (n = 40)"]
        A6["SciELO (n = 40)"]
        A7["Scopus, Web of Science (pending)"]
    end
    A1 & A2 & A3 & A4 & A5 & A6 --> B["Records identified (n = 240)"]
    B --> C["Duplicates removed (n = 32)"]
    B --> D["Records screened, title and abstract (n = 208)"]
    D --> E["Records excluded (n = 125)<br/>E1 no evaluation: 52<br/>Outside review question: 47<br/>Before 2018: 14<br/>E3 non-text data: 7<br/>Not a single study: 5"]
    D --> F["Reports sought for full-text eligibility (n = 83)<br/>IEEE 17 · ACM 20 · ACL 14 · ScienceDirect 22 · arXiv 10 · SciELO 0"]
    F --> G["Full-text eligibility, E1–E4, two reviewers (next stage)"]
    G --> H["Studies included (reported after full-text review)"]
```

A rendered version is in `prisma_flow_preliminary.png`.

## 4. Files

| File | Content |
|---|---|
| `search_log.csv` | 240 records: query, database, URL, title, year, record key, decision, reason |
| `counts_by_database.csv` | The table of section 2 |
| `retained_for_full_text.csv` | The 83 records that go to full-text eligibility |
| `prisma_flow_preliminary.png` | Flow diagram with the counts per database |

## 5. Limits of this run

- Only the first 10 results per query and database; the native interfaces will return many more.
- Title-and-abstract screening was done by one reviewer; the final search uses two.
- Scopus and Web of Science are not yet searched.
- The number of included studies is not reported until the full-text stage is done.
