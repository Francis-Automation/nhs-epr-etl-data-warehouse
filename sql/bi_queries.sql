-- NHS EPR Star-Schema Data Warehouse: Core BI Reporting Queries

-- 1. Specialty Activity & Average Length of Stay (LOS) Summary
SELECT s.Specialty_Code, s.Specialty_Name,
       COUNT(f.Spell_ID) AS Total_Spells,
       SUM(CASE WHEN f.Admission_Method = 'Emergency' THEN 1 ELSE 0 END) AS Emergency_Spells,
       ROUND(AVG(f.Length_Of_Stay_Days), 1) AS Avg_LOS_Days
FROM fact_inpatient_spells f
JOIN dim_specialty s ON f.Specialty_Code = s.Specialty_Code
GROUP BY s.Specialty_Code, s.Specialty_Name
ORDER BY Total_Spells DESC;

-- 2. Active Inpatient Bed Census
SELECT f.Spell_ID, p.NHS_Number, p.Surname || ', ' || p.First_Name AS Patient_Name,
       s.Specialty_Name, f.Admission_Date
FROM fact_inpatient_spells f
JOIN dim_patient p ON f.NHS_Number = p.NHS_Number
JOIN dim_specialty s ON f.Specialty_Code = s.Specialty_Code
WHERE f.Discharge_Outcome = 'Active Inpatient';

-- 3. Long-Stay Patients (LOS >= 7 Days)
SELECT f.Spell_ID, p.Surname, s.Specialty_Name, f.Admission_Method, f.Length_Of_Stay_Days
FROM fact_inpatient_spells f
JOIN dim_patient p ON f.NHS_Number = p.NHS_Number
JOIN dim_specialty s ON f.Specialty_Code = s.Specialty_Code
WHERE f.Length_Of_Stay_Days >= 7;
