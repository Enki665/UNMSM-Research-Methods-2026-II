# Datasheet — SINADA open-data snapshot

## Motivation

Public dataset of environmental complaints registered in SINADA, published by OEFA on the Plataforma Nacional de Datos Abiertos. Used here to measure the baseline of the problem, select the pilot regional governments and train the competence agent v0.

## Composition

- File: `05_Reproducible_ML_Pipeline/data/raw/Denuncias_SINADA.xlsx`, sheet `BASE DE DATOS`.
- SHA-256: `b438cf8c2efb3829ee7b6a87c9dd17eabeaff6620192407496674bb2843de9e3`.
- 17,823 records, 23 columns, registered from 17 Jan 2019 to 28 Feb 2025. The 560 records of 2025 have no attributes, so analyses use 2019–2024 (17,263 records).
- Columns: SINADA code, reception channel, department, province, district, registration date, economic activity, 14 affected-component flags (water, air, soil, fauna, flora, population, effluents, solid waste, gases/smoke, particulate matter, logging, non-ionizing radiation, visual source, noise source), competence type (direct / indirect / mixed) and status (in follow-up / closed / archived).
- No names, identity numbers or complaint texts.

## Collection and preprocessing

Collected by OEFA through SINADA. Preprocessing in `data.py`: accents removed and upper case (the same category appears as, for example, *WEB* and *Web*), years restricted to 2019–2024, Lima Metropolitana split from the Lima regional government.

## Known issues

- Missing values: competence type 567 records, status 2,913 records, economic activity 609 records (whole snapshot).
- Status is a snapshot at publication date: complaints still in follow-up may close later.
- No destination agency, dates of attention or text.

## Uses and limits

Suitable for baseline indicators and structured-field models. Not suitable for evaluating the full artifact, which needs the complaint texts and destination agencies requested from OEFA.
