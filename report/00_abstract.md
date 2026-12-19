# ABSTRACT — taslak 

> Durum: iskelet (19.12.2026). **Köşeli parantezli yerler Adnan'ın test sonuçları gelince doldurulacak.** 
> Test sonucunda en iyi model LR değil de başka bir model çıkarsa 4. cümle ona göre değişir. CV'de ilk üç model çok yakın olduğu için bu mümkün.

*Abstract*—Employee attrition is costly, and predicting which employees are likely to leave enables early retention measures. This study predicts attrition on a modified IBM HR Analytics dataset with 1,499 records, of which only 16% are leavers. Exploratory analysis revealed duplicate records, explicit and hidden missing values, out-of-range values, and derived or uninformative attributes, which were resolved before modeling; all data-dependent preprocessing was fitted on the training set only. Five classifiers (decision tree, random forest, naive Bayes, k-nearest neighbors, and logistic regression) were tuned by stratified cross-validation and combined with class weighting or SMOTE to address class imbalance. On the held-out test set, [MODEL] achieved the best F1-score of [F1] with a recall of [RECALL] and a PR-AUC of [PR-AUC], whereas the majority-class baseline reached [ACC_DUMMY] accuracy without detecting any leaver. Balancing strategies changed the F1-score far more than the choice among the best three models, and overtime, job level, and working experience emerged as the most influential factors [ADNAN'IN FEATURE IMPORTANCE SONUCUNA GÖRE DOĞRULA].

*Index Terms*—Employee attrition, class imbalance, classification, data preprocessing, SMOTE.
