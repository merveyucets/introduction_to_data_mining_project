# I. INTRODUCTION  — taslak (Merve, Ü1)

> Durum: taslak bitti (18.12.2026). Bütçe 180–220 kelime / ≈0,35 sayfa.
> Birleştirmede kontrol edilecek: (ii) ve (iii) maddeleri Ertuğrul/Adnan'ın işi gerçekten yapıldıysa kalır (özellikle ablation).
> AI notu: 1. ve 2. paragrafların son hali, Merve'nin taslakları ve geri bildirimler üzerinden Claude tarafından düzenlendi. 3. paragraf Merve'nin.

Employee attrition (turnover) is costly for organizations: voluntary turnover is estimated to cost 1.5 to 5 times an employee's annual salary [1]. Beyond these direct costs, turnover disrupts projects, undermines team cohesion, and reduces productivity [1]. Predicting which employees are likely to leave from historical HR data allows organizations to take proactive retention measures before talent is lost [1].

We formulate attrition prediction as binary classification on a modified version of the IBM HR Analytics dataset [2], whose original version is widely used in turnover research [1]. The task poses two challenges. First, only 16% of employees in the dataset left, so a model predicting "No" for everyone reaches 84% accuracy without finding a single leaver. Second, the data contain duplicates, explicit and hidden missing values, out-of-range values, and redundant or uninformative attributes that can distort learning or inflate test scores.

This study aims to build and reliably compare several classifiers under class imbalance and data quality constraints. Its main contributions are (i) systematically identifying and resolving data quality issues based on exploratory analysis, (ii) evaluating multiple classification models within a leakage-free pipeline using evaluation metrics suited to imbalanced data, and (iii) examining the impact of the applied preprocessing and balancing strategies on model performance.

---

## Bu bölümde kullanılan kaynaklar (Affan'a → References)

> Numaralar geçici. IEEE'de metinde ilk geçiş sırasına göre verilir, son numaralandırma birleştirmede yapılacak.

[1] E. Pöppel, A. Schiller, and L. Weinfurtner, "Analyzing voluntary employee turnover: A data-driven explanatory modeling approach," *Decis. Support Syst.*, vol. 208, 2026, Art. no. 114713, doi: 10.1016/j.dss.2026.114713.

[2] P. Subhash, "IBM HR Analytics Employee Attrition & Performance," Kaggle, 2017. [Online]. Available: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset (accessed Dec. 18, 2026).
  ⚠️ Yazar adı, yıl ve başlık Kaggle sayfasından doğrulanmalı (Claude hafızadan yazdı).
