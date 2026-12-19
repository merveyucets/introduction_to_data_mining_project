# II-C. Classification Methods  — taslak 



*1) Selected classifiers:* Five classifiers from different families were compared. A Decision Tree (DT) was chosen for its interpretable rules, and a Random Forest (RF) [4] to reduce the variance of a single tree by averaging 300 trees. Gaussian Naive Bayes (NB) serves as a fast probabilistic baseline, k-Nearest Neighbors (KNN) represents distance-based learning, and Logistic Regression (LR) provides a linear reference model.

*2) Implementation:* Each classifier was placed in one pipeline with the preprocessing steps of Sec. II-B, so imputation, encoding, and scaling were refitted inside every cross-validation fold. Standardization was applied for KNN, LR, and NB but not for the tree models. NB was scaled because its variance smoothing is proportional to the largest feature variance, which would otherwise mask the binary attributes. Hyperparameters (e.g., tree depth and leaf size, number of neighbors, regularization strength) were tuned by grid search with stratified 5-fold cross-validation on the training set only, using the F1-score of the leaver class as the selection criterion [3].

*3) Class imbalance:* Three strategies were compared for every model: no balancing, class weights inversely proportional to class frequencies (DT, RF, LR), and SMOTE oversampling [5] applied only to the training folds through an imbalanced-learn pipeline [6]. For each classifier, the strategy with the highest cross-validated F1-score was retained: class weights for DT and RF, SMOTE for KNN and LR, and no balancing for NB. Because SMOTE interpolates between neighbors, it produces fractional values in one-hot encoded columns, which is a known limitation for mixed-type data.

---

## Model seçimi (CV) — Results bölümü için malzeme (Adnan'a)

> Rapor sayfa sınırı dar. Öneri: CV F1 sütununu Adnan'ın test tablosuna (Table II) eklemek; ayrı bir CV tablosu açmamak. Aşağıdaki metin Results'a (Adnan'ın bölümüne) bir paragraf olarak eklenebilir.

Selected configurations (5-fold CV on 1,176 training records, mean ± std):

```
Model | Balancing | Best hyperparameters | CV F1 | CV Recall | CV Precision | CV ROC-AUC | CV PR-AUC | Train–CV F1 gap
LR  | SMOTE        | alpha = 0.01 (C = 100)                    | 0.505 ± 0.053 | 0.705 | 0.396 | 0.818 | 0.557 | 0.044
RF  | class weight | max_depth 10, max_features 0.5, min_leaf 5 | 0.503 ± 0.051 | 0.532 | 0.485 | 0.774 | 0.479 | 0.365
NB  | none         | var_smoothing 0.3                          | 0.485 ± 0.056 | 0.447 | 0.539 | 0.763 | 0.529 | 0.058
DT  | class weight | entropy, max_depth 3, min_leaf 20          | 0.447 ± 0.042 | 0.605 | 0.360 | 0.725 | 0.334 | 0.054
KNN | SMOTE        | k = 21, Manhattan, uniform                 | 0.420 ± 0.070 | 0.532 | 0.349 | 0.732 | 0.393 | 0.174
```

Taslak paragraf (İngilizce, Results için):

The top three models were within 0.02 F1 of each other in cross-validation (LR 0.505, RF 0.503, NB 0.485), which is smaller than the standard deviation across folds (0.05–0.06); the ranking metrics, however, favored LR (ROC-AUC 0.82, PR-AUC 0.56 versus 0.76–0.77 and 0.48–0.53 for NB and RF). Balancing mattered most for the tree models: without it, RF reached a training F1 of 1.00 but detected only 18% of leavers in validation (CV F1 0.29), although its PR-AUC (0.48) was almost unchanged, indicating that the default 0.5 threshold rather than the ranking was the problem. SMOTE lowered the F1 of NB from 0.49 to 0.36 by trading precision (0.24) for recall (0.74). KNN remained the weakest model even with 21 neighbors, consistent with distances becoming less informative in 48 mostly one-hot dimensions. The selected DT was limited to depth 3 (Fig. X) and splits first on OverTime, then on total working years and job level, matching the associations found in Sec. II-A.

Fig. X altyazı önerisi (yer kalırsa, `outputs/figures/f5_tree.png`, çift sütun genişliği):
Fig. X. First three levels of the selected decision tree (class-weighted, depth 3). Each node shows the share of training records and the class-weighted proportions [stay, leave].

## Gözlemler (günlük için, rapora girmesi şart değil)
- LR'nin üç dengeleme sürümü birbirine çok yakın (F1 0.482–0.505). Seçim kuralı CV F1 olduğu için SMOTE seçildi; PR-AUC'ye göre seçseydik dengesiz LR (0.611) seçilirdi. Adnan'ın threshold analizi bu farkı zaten kapatır.
- LR'de alpha = 0.1 ve 0.01 (C = 10 ve 100) aynı F1'i veriyor (düzenlileştirme bu noktada etkisiz), yani ızgaranın kenarı sorun değil. sklearn 1.10'da C kullanımdan kalktığı için kodda alpha = 1/C kullanılıyor.
- RF hâlâ aşırı öğreniyor (train F1 0.87, CV 0.50) ama kısıtlanmış ağaçlar (max_depth 10, min_leaf 5) kısıtsızlara göre CV'de daha iyi.
