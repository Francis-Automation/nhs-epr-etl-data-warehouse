import pandas as pd

raw_spells = [
    ["SPL-9001", "943-476-5919", "  okafor ", "Chinedu", "1988-04-12", "Male", "M14", "CARD", "Cardiology", "2026-11-01", "2026-11-04", "Elective", "Discharged Home"],
    ["SPL-9001", "943-476-5919", "OKAFOR", "Chinedu", "1988-04-12", "Male", "M14", "CARD", "Cardiology", "2026-11-01", "2026-11-04", "Elective", "Discharged Home"],
    ["SPL-9002", "485-777-3456", "eze", "Ngozi", "1995-11-23", "Female", "B15", "ORTH", "Trauma & Orthopaedics", "2026-11-02", "2026-11-08", "Emergency", "Discharged Home"],
    ["SPL-9003", "612-890-1122", "Smith ", "John", "1964-02-19", "Male", "AL10", "RESP", "Respiratory Medicine", "2026-11-03", "2026-11-12", "Emergency", "Transferred"],
    ["SPL-9004", "729-334-8890", "Patel", "Priya", "1991-08-30", "Female", "WD17", "GAST", "Gastroenterology", "2026-11-05", "2026-11-06", "Elective", "Discharged Home"],
    ["SPL-9005", "831-552-9011", "  jones", "David", "1952-12-04", "Male", "SG1", "CARD", "Cardiology", "2026-11-06", "2026-11-02", "Emergency", "Discharged Home"],
    ["SPL-9006", "504-119-6677", "Uche", "Amaka", "2001-09-14", "Female", "EN5", "GENM", "General Medicine", "2026-11-07", None, "Emergency", "Active Inpatient"],
    ["SPL-9007", None, "Unknown", "Walk-In", "1980-01-01", "Male", "AL10", "GENM", "General Medicine", "2026-11-08", "2026-11-09", "Emergency", "Discharged Home"],
    ["SPL-9008", "910-665-4321", "brown", "Sarah", "1977-05-16", "Female", "HP2", "ORTH", "Trauma & Orthopaedics", "2026-11-09", "2026-11-15", "Elective", "Discharged Home"],
]

cols = [
    "Spell_ID", "NHS_Number", "Surname", "First_Name", "DOB", "Gender", "Postcode_Outward",
    "Specialty_Code", "Specialty_Name", "Admission_Date", "Discharge_Date", "Admission_Method", "Discharge_Outcome"
]

pd.DataFrame(raw_spells, columns=cols).to_csv("data/raw_epr_extract.csv", index=False)
print("SUCCESS: Generated data/raw_epr_extract.csv")
