# PRISMA 2020 Review Protocol v1.0

PhD in Deep Tech — UNMSM · Edgar Aldair Quispe Huaman

## 1. Review question

How have AI systems been designed and evaluated to route and follow up citizen complaints, and how do they handle the law in force? (PRISMA 2020: Page et al., 2021)

## 2. Eligibility

| Code | Criterion |
|---|---|
| I1 | Reports an empirical evaluation (offline or in the field) |
| I2 | Public-sector, regulatory or legal setting |
| I3 | Peer-reviewed article or archived preprint |
| E1 | No evaluation (position or concept paper) |
| E2 | Private customer service only |
| E3 | Non-text data only (images, sensors) |
| E4 | Full text not available |

## 3. Sources and limits

Scopus, Web of Science, IEEE Xplore, ACM Digital Library, ACL Anthology and SciELO · 2018–2026 · English, Spanish and Portuguese.

## 4. Search string (blocks combined with AND)

| Block | Terms (OR within block) |
|---|---|
| Artifact | “large language model” · “retrieval-augmented” · “multi-agent” · “text classification” |
| Domain | complaint* · grievance* · petition* · “environmental enforcement” |
| Function | routing · triage · classification · “follow-up” |
| Constraint | “law in force” · temporal · “human-in-the-loop” · “field evaluation” |

## 5. Search validation (seed set)

The string must retrieve these known studies; if one is missed, the string is revised and the change logged:

Saavedra (2023); Assunção et al. (2023); Buntaine et al. (2024); Kong et al. (2023); Beskorovainyi (2026); Magesh et al. (2025); de Martim (2025); Yao et al. (2026).

## 6. Flow and coding

Identification (records, duplicates removed in Zotero) → screening of titles and abstracts (I1–I3) → full-text eligibility (E1–E4, two reviewers, disagreements resolved by discussion, κ reported) → inclusion. Included studies are coded by function, handling of the law in force, evaluation level (offline / field) and setting.

**Counts per stage (preliminary run, 2026-12-20).** A first run of four queries on six databases (first 10 records per query and database) identified 240 records, 40 per database (IEEE Xplore, ACM DL, ACL Anthology, ScienceDirect, arXiv, SciELO). After removing 32 duplicates, 208 records were screened by title and abstract, 125 were excluded and 83 go to full-text eligibility (IEEE 17, ACM 20, ACL 14, ScienceDirect 22, arXiv 10, SciELO 0). Scopus and Web of Science are pending. The number of included studies is reported after the full-text stage. Log, counts and flow diagram: `preliminary_run/`.

## 7. Gaps the review must confirm

| Gap | Evidence | Response of this thesis |
|---|---|---|
| Technology for state capacity targets detecting the harm | Saavedra, 2023; Assunção et al., 2023 | Target the handling of the complaint |
| Complaint classifiers are evaluated offline | Kong et al., 2023; Beskorovainyi, 2026 | Measure outcomes in the field |
| Legal RAG fails to retrieve the law in force | Magesh et al., 2025; Yao et al., 2026 | Retrieval filtered by validity dates |
| Single-step models: routing ends the task | Same studies | Agents link routing to follow-up |
| No experiments in subnational agencies of developing countries | None found in the seed set | Peru’s regional governments |

## References

- Page, M. J., McKenzie, J. E., Bossuyt, P. M., et al. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. *BMJ, 372*, n71.
- Full references of the seed set: `03_Research_Protocol` and the thesis project (section VII).
