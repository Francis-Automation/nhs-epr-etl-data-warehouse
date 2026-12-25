import sqlite3
import pandas as pd

df = pd.read_csv("data/raw_epr_extract.csv")
print(f"Extracted {len(df)} raw rows from EPR.")

df["Surname"] = df["Surname"].astype(str).str.strip().str.upper()
df["First_Name"] = df["First_Name"].astype(str).str.strip().str.title()
df["Admission_Date"] = pd.to_datetime(df["Admission_Date"])
df["Discharge_Date"] = pd.to_datetime(df["Discharge_Date"])
df["Length_Of_Stay_Days"] = (df["Discharge_Date"] - df["Admission_Date"]).dt.days

quarantine_mask = (
    df["NHS_Number"].isna() |
    df.duplicated(subset=["Spell_ID"], keep="first") |
    (df["Length_Of_Stay_Days"] < 0)
)

df_quarantine = df[quarantine_mask].copy()
df_clean = df[~quarantine_mask].copy()

df_quarantine.to_csv("data/dq_quarantine_log.csv", index=False)
print(f"Quarantined {len(df_quarantine)} invalid/duplicate rows -> data/dq_quarantine_log.csv")
print(f"Validated {len(df_clean)} clean rows for Data Warehouse load.")

dim_patient = (
    df_clean[["NHS_Number", "Surname", "First_Name", "DOB", "Gender", "Postcode_Outward"]]
    .drop_duplicates(subset=["NHS_Number"])
    .reset_index(drop=True)
)

dim_specialty = (
    df_clean[["Specialty_Code", "Specialty_Name"]]
    .drop_duplicates(subset=["Specialty_Code"])
    .reset_index(drop=True)
)

fact_spells = df_clean[[
    "Spell_ID", "NHS_Number", "Specialty_Code", "Admission_Date",
    "Discharge_Date", "Length_Of_Stay_Days", "Admission_Method", "Discharge_Outcome"
]].copy()
fact_spells["Admission_Date"] = fact_spells["Admission_Date"].dt.strftime("%Y-%m-%d")
fact_spells["Discharge_Date"] = fact_spells["Discharge_Date"].dt.strftime("%Y-%m-%d")

conn = sqlite3.connect("data/nhs_warehouse.db")
dim_patient.to_sql("dim_patient", conn, if_exists="replace", index=False)
dim_specialty.to_sql("dim_specialty", conn, if_exists="replace", index=False)
fact_spells.to_sql("fact_inpatient_spells", conn, if_exists="replace", index=False)

conn.execute("DROP VIEW IF EXISTS vw_specialty_los_summary;")
conn.execute("""
CREATE VIEW vw_specialty_los_summary AS
SELECT
    s.Specialty_Code,
    s.Specialty_Name,
    COUNT(f.Spell_ID) AS Total_Spells,
    SUM(CASE WHEN f.Admission_Method = 'Emergency' THEN 1 ELSE 0 END) AS Emergency_Spells,
    ROUND(AVG(f.Length_Of_Stay_Days), 1) AS Avg_LOS_Days
FROM fact_inpatient_spells f
JOIN dim_specialty s ON f.Specialty_Code = s.Specialty_Code
GROUP BY s.Specialty_Code, s.Specialty_Name;
""")
conn.commit()

summary = pd.read_sql_query("SELECT * FROM vw_specialty_los_summary;", conn)
conn.close()

print("\n=== BI WAREHOUSE VIEW: vw_specialty_los_summary ===")
print(summary.to_string(index=False))
