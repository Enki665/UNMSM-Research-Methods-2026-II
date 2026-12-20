# PRISMA 2020 — Preliminary search run (2026-12-20)

**Status:** preliminary run on the open search indexes of each database, made to test the search strings and to give the flow diagram real counts per database. It does not replace the final search. The final search runs the full strings in the native interface of each database, adds Scopus and Web of Science (licensed, through the UNMSM library access), exports to Zotero and is screened by two reviewers (κ reported).

## 1. Search strategy of this run

| ID | Concept block | Query (English; Spanish for SciELO) |
|---|---|---|
| Q1 | AI routing and classification of citizen complaints in government | complaint classification routing government machine learning / LLM — SciELO: *clasificación de denuncias ciudadanas inteligencia artificial administración pública* |
| Q2 | Legal RAG and the law in force (temporal validity) | retrieval-augmented generation legal norms temporal validity law in force — SciELO: *inteligencia artificial normativa jurídica recuperación de información vigencia de normas* |

The first 10 records of each query in each database were logged (2 queries × 6 databases × 10 = 120 records). Every record, its URL, the decision and the reason are in `search_log.csv`.

Screening of titles and abstracts used the protocol criteria (I1–I3, E1–E4) plus three formal checks: publication window 2018–2026, record is a single study (not a proceedings volume, author profile or blog), and fit with the review question (routing, follow-up or law-in-force handling).

## 2. Counts per database

| Database | Identified | Duplicates removed | Screened | Excluded | Retained for full text |
|---|---:|---:|---:|---:|---:|
| IEEE Xplore | 20 | 0 | 20 | 6 | 14 |
| ACM Digital Library | 20 | 2 | 18 | 3 | 15 |
| ACL Anthology | 20 | 3 | 17 | 6 | 11 |
| ScienceDirect | 20 | 2 | 18 | 4 | 14 |
| arXiv | 20 | 8 | 12 | 7 | 5 |
| SciELO | 20 | 4 | 16 | 16 | 0 |
| Scopus | pending (licensed) | – | – | – | – |
| Web of Science | pending (licensed) | – | – | – | – |
| **Total** | **120** | **19** | **101** | **42** | **59** |

Duplicates are versions of the same record (PDF and landing page, arXiv v1–v5) and records already found in another database (EKLI-Attention in ACM DL and ScienceDirect; CitySolution in arXiv and ScienceDirect).

By query: Q1 gave 60 records → 27 retained; Q2 gave 60 records → 32 retained.

Reasons for exclusion (n = 42): no evaluation, E1 (24); outside the review question (8); published before 2018 (5); not a single study (4); non-text data, E3 (1).

SciELO returned no eligible record: the Spanish-language results were essays, normative analyses and reviews without an evaluated system. This is itself a finding for the gap analysis (no evaluated Latin American system in this run).

## 3. PRISMA 2020 flow diagram

```mermaid
flowchart TD
    subgraph ID[Identification]
        A1["IEEE Xplore (n = 20)"]
        A2["ACM DL (n = 20)"]
        A3["ACL Anthology (n = 20)"]
        A4["ScienceDirect (n = 20)"]
        A5["arXiv (n = 20)"]
        A6["SciELO (n = 20)"]
        A7["Scopus, Web of Science (pending)"]
    end
    A1 & A2 & A3 & A4 & A5 & A6 --> B["Records identified (n = 120)"]
    B --> C["Duplicates removed (n = 19)"]
    B --> D["Records screened, title and abstract (n = 101)"]
    D --> E["Records excluded (n = 42)<br/>E1 no evaluation: 24<br/>Outside review question: 8<br/>Before 2018: 5<br/>Not a single study: 4<br/>E3 non-text data: 1"]
    D --> F["Reports sought for full-text eligibility (n = 59)<br/>IEEE 14 · ACM 15 · ACL 11 · ScienceDirect 14 · arXiv 5 · SciELO 0"]
    F --> G["Full-text eligibility, E1–E4, two reviewers (next stage)"]
    G --> H["Studies included (reported after full-text review)"]
```

A rendered version is in `prisma_flow_preliminary.png`.

## 4. Files

| File | Content |
|---|---|
| `search_log.csv` | 120 records: query, database, URL, title, year, record key, decision, reason |
| `counts_by_database.csv` | The table of section 2 |
| `retained_for_full_text.csv` | The 59 records that go to full-text eligibility |
| `prisma_flow_preliminary.png` | Flow diagram with the counts per database |

## 5. Limits of this run

- Only the first 10 results per query and database; the native interfaces will return many more.
- Title-and-abstract screening was done by one reviewer; the final search uses two.
- Scopus and Web of Science are not yet searched.
- The number of included studies is not reported until the full-text stage is done.
