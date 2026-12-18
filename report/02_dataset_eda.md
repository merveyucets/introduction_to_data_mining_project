# II. DATASET AND METHODOLOGY — A. Dataset and Exploratory Data Analysis  — taslak (Merve, Ü1)

> Durum: taslak bitti (19.12.2026). Bütçe 250–300 kelime / ≈0,5 sayfa (Table I, Fig. 1, Fig. 2 hariç).
> Plan: giriş ✔ · 1) Class distribution ✔ · 2) Data quality ✔ (Table I, Fig. 2) · 3) Relationships with attrition ✔ (Fig. 1b–d)
> Yer sıkışırsa ilk kısaltılacaklar: 3)'teki "(all p < 10⁻⁵)", giriş paragrafının 2. cümlesi.

The course-provided modified IBM HR Analytics dataset [2] contains 1,499 records and 39 columns: 38 attributes (17 numeric, 9 ordinal, 5 nominal, 3 binary, 4 identifier/constant) and the binary target Attrition. This descriptive analysis was performed on the full dataset, whereas all data-driven preprocessing steps (imputation, scaling, and balancing) were fitted exclusively on the training set (Sec. II-B).

*1) Class distribution:* The target Attrition is imbalanced, containing 1,259 No (84.0%) and 240 Yes (16.0%) records in the raw data (approximately 5.2:1; Fig. 1a). Consequently, F1-score and recall of the minority class, alongside PR-AUC, serve as primary evaluation metrics rather than accuracy alone.

[FIG. 1 → outputs/figures/fig1_eda_overview.png · tek sütun genişliği (3,5 inç), küçültmeden · ilk atıftan sonra, sütunun üstüne/altına]
Fig. 1. (a) Class distribution of Attrition in the raw data (n = 1,499). (b)–(d) Attrition rate by overtime, marital status, and business travel frequency; the dashed line marks the overall attrition rate (16%).
<!-- AI notu: Fig. 1 altyazısı Claude tarafından yazıldı. -->

*2) Data quality:* Table I summarizes the issues in the raw data. Although the IQR rule flagged 867 values, most reflect naturally right-skewed distributions. Sorted values showed clear jumps only in MonthlyIncome (19,973 → 36,371) and DistanceFromHome (29 → 75). These 24 values were set to missing instead of deleted or clipped to avoid losing valid data or creating artificial values. CareerTenure (≈ 2 × YearsAtCompany, r = 0.999) and CompensationEstimate (≈ 1.5 × MonthlyIncome) are derived attributes (Fig. 2) and were dropped as redundant. In the 10 out-of-range MonthlyIncome rows, the CompensationEstimate/MonthlyIncome ratio dropped from 1.5 to 0.09–0.68, giving independent evidence of data errors. Some missing values in JobRole were hidden as "<undefined>", and missingness was unrelated to attrition (χ², all p > 0.05), supporting simple imputation. Duplicate records were removed before the train/test split to prevent overlap between training and test sets, and uninformative noise attributes were dropped.

TABLE I
DATA QUALITY ISSUES IN THE RAW DATASET (1,499 RECORDS)
[TABLE I → Word'de gerçek tablo olarak (resim değil) · başlık tablonun ÜSTÜNDE · sütunun üstüne/altına · 8 pt, sola hizalı, yalnızca yatay çizgiler]
[Rapor sürümü 8 satır (CSV 14 satırdan birleştirildi). Word: yapıştır → Ekle › Tablo › Metni Tabloya Dönüştür › Diğer: | ]

```
Issue | Attribute(s) | Count | Action
Duplicate records | all attributes | 29 | Removed before split
Constant / identifier | EmployeeCount, Over18, StandardHours, EmployeeNumber | 4 columns | Dropped
Derived (redundant) | CareerTenure (≈2 × YearsAtCompany, 30 invalid values), CompensationEstimate (≈1.5 × MonthlyIncome) | 2 columns | Dropped
Noise (uninformative) | DepartmentGroup (χ² p = 0.999), SurveyScore (Mann-Whitney p = 0.74) | 2 columns | Dropped
Missing values | MonthlyIncome / DistanceFromHome / WorkLifeBalance | 447 / 76 / 75 | Imputed (training set only)
Hidden missing | JobRole = "<undefined>" | 74 | Treated as missing
Out-of-range | MonthlyIncome > 19,999 / DistanceFromHome > 29 | 10 / 14 | Set to missing
Consistency checks | tenure attributes vs. age | 0 violations | None needed
```
<!-- AI notu: 8 satırlık rapor sürümü Claude tarafından hazırlandı. -->


[FIG. 2 → outputs/figures/fig2_corr_compact.png · tek sütun genişliği (3,5 inç), küçültmeden · altyazı figürün ALTINDA]
Fig. 2. Pearson correlations among selected numeric attributes in the raw data. CareerTenure duplicates YearsAtCompany (r = 1.00) and CompensationEstimate tracks JobLevel and MonthlyIncome (r = 0.95 and 0.85; the latter is lowered by the 10 out-of-range incomes), whereas SurveyScore is uncorrelated with all attributes (|r| ≤ 0.04).
<!-- AI notu: Fig. 2 altyazısı Claude tarafından yazıldı. -->

*3) Relationships with attrition:* Fig. 1b–d shows OverTime, MaritalStatus, and BusinessTravel, selected for having the strongest χ² associations with few categories (all p < 10⁻⁵). JobRole was also strongly associated with attrition (χ², p < 10⁻¹³), peaking among Sales Representatives (37.0%) versus Research Directors (2.5%). On numeric attributes, leavers were younger (median 32 vs. 36), earned less (3,102 vs. 5,204), and had lower job levels and fewer stock options (Mann-Whitney, all p < 10⁻⁹).
