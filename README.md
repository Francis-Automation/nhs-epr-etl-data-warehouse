# NHS EPR ETL & Star-Schema Data Warehouse

An end-to-end healthcare Business Intelligence (BI) ETL pipeline that extracts raw Electronic Patient Record (EPR) inpatient spells, quarantines duplicate/invalid rows, and loads a clean Star Schema (`dim_patient`, `dim_specialty`, `fact_inpatient_spells`) in SQLite for Power BI and Excel reporting.

## Pipeline Steps
1. `src/generate_raw_epr.py`: Generates raw EPR extract (`data/raw_epr_extract.csv`) with realistic data quality errors.
2. `src/run_etl.py`: Cleans text formatting, flags duplicates/missing NHS numbers/negative LOS into `data/dq_quarantine_log.csv`, and loads `data/nhs_warehouse.db` + `vw_specialty_los_summary`.
3. `sql/bi_queries.sql`: Ready-to-run SQL reporting queries for Specialty LOS, Active Bed Census, and Long-Stay patients.
