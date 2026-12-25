# NHS EPR ETL & Star-Schema Data Warehouse

An end-to-end healthcare Business Intelligence (BI) ETL pipeline that extracts raw Electronic Patient Record (EPR) inpatient spells, quarantines duplicate and invalid rows, and loads a clean Star Schema (`dim_patient`, `dim_specialty`, `fact_inpatient_spells`) in SQLite for Power BI and Excel reporting.

## Pipeline Steps
1. `src/generate_raw_epr.py`: Generates a raw EPR inpatient extract (`data/raw_epr_extract.csv`) with realistic data quality errors (duplicate `Spell_ID` records, whitespace/casing issues, missing `NHS_Number`, and negative Length of Stay date typos).
2. `src/run_etl.py`: Standardizes text formatting, flags and quarantines invalid/duplicate rows into `data/dq_quarantine_log.csv`, and loads `data/nhs_warehouse.db` alongside the aggregated reporting view `vw_specialty_los_summary`.
3. `sql/bi_queries.sql`: Ready-to-run SQL reporting queries for Specialty Average Length of Stay (LOS), Active Inpatient Bed Census, and Long-Stay (7+ days) patient tracking.

## Repository Structure
* `src/generate_raw_epr.py` — Synthetic raw hospital EPR extract generator
* `src/run_etl.py` — Python `pandas` & `sqlite3` ETL, deduplication, and data-quality quarantine script
* `data/raw_epr_extract.csv` — Raw synthetic hospital EPR inpatient extract
* `data/dq_quarantine_log.csv` — Audit log of quarantined duplicate and invalid records
* `data/nhs_warehouse.db` — SQLite Star-Schema Data Warehouse (`dim_patient`, `dim_specialty`, `fact_inpatient_spells`, and `vw_specialty_los_summary`)
* `sql/bi_queries.sql` — SQL queries for NHS specialty LOS, active bed census, and stranded patient reporting

---
*Disclaimer: All patient IDs, NHS Numbers, clinical specialties, and admission/discharge figures in this repository are 100% synthetic dummy data created for portfolio demonstration in compliance with UK GDPR and NHS Information Governance standards.*
