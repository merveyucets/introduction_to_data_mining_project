# YAPILACAKLAR – IDM 2026 Projesi (Çalışan Ayrılması Tahmini)

> **Bu dosya ne?** Projenin işlerini maddeler halinde toplayan bir **öneri** listesi. Merve, Claude (yapay zekâ) ile birlikte yönergeyi ve veri setini inceleyip bu listeyi hazırladı. Gemini ve ChatGPT'nin önerileri de karşılaştırıldı (ayrıntılar `claude.md` dosyasında).
>
> **Bu liste kesin değil.** Herkes kendi bölümünü kendisi de analiz edebilir. Bir maddeyi gereksiz bulursan, farklı bir yöntem denemek istersen ya da eksik bir şey görürsen değiştirmekten çekinme. Tek ricamız, değişikliği ve gerekçesini `PROJE_GUNLUGU.md` dosyasına not etmen. Böylece diğerleri de haberdar olur. Önerileri uygun bulursan aynen devam edebilirsin: her maddenin **neden** orada olduğu yanında yazıyor.
>
> **Kullanım önerisi:** Biten maddenin `[ ]` işaretini `[x]` yapıp yanına adını yazabilirsin, örn. `[x] (Merve)`. Başlamadan önce `PROJE_GUNLUGU.md` dosyasına göz atmak, kimin ne yaptığını görmek için faydalı olur.
>
> Son teslim: **21 Aralık 2026, 09:00**. Önerimiz, son güne kalmamak için **20 Aralık akşamı** yüklemek.

## 📊 Genel ilerleme

🟩🟩🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ **%46** (35 alt adımın 16'sı bitti)

🟩 Bitti · 🟨 Devam ediyor / sıradaki · ⬜ Başlamadı · 🟥 Engelli. Her bölüm başlığının yanında o bölümün çubuğu var. Ayrıntılı pano `PROJE_GUNLUGU.md` → Durum Panosu'nda.

---

## Rol dağılımı (4 kişi = 4 ana yapı)

Rapor bölümlerinin dağılımı da bir öneri. Kim neyi yazmak isterse ona göre değiştirebiliriz.

| Rol | Yönergedeki ana yapı | Kişi | Kod dosyası | Rapordaki sorumluluk |
|---|---|---|---|---|
| **Ü1** | Dataset Exploration & EDA | Merve | `code/eda.py` | Introduction + Methodology'deki "Dataset & EDA" kısmı |
| **Ü2** | Data Preprocessing | Affan | `code/preprocessing.py` | Methodology'deki "Preprocessing" kısmı + References |
| **Ü3** | Classification | Ertuğrul | `code/models.py` | Methodology'deki "Classification Methods" kısmı + Abstract |
| **Ü4** | Model Evaluation | Adnan | `code/evaluation.py` | Experimental Results + Discussion and Conclusion |
| Temsilci | _(Ü? seçilecek)_ | | `code/main.py` | IEEE şablonuna birleştirme, son kontrol, yükleme |

**Neden ortak bir düzen öneriyoruz?** Dört bölüm birbirine bağlı: EDA → Preprocessing → Classification → Evaluation. Sırayla çalışırsak her kişi bir öncekini beklemek zorunda kalır. Aşağıdaki ortak düzen ve fonksiyon adları üzerinde anlaşırsak dördümüz de aynı anda çalışabiliriz. Sonunda parçalar da sorunsuz birleşir. Daha iyi bir fikrin varsa birlikte değiştirebiliriz.

---

## 0. ORTAK HAZIRLIK (herkes, 16 Aralık)   🟩🟩🟩🟩🟩⬜⬜ 5/7

### 0.1 Ortam  _(her kişi kendi bilgisayarında)_
| Adım | Merve | Affan | Ertuğrul | Adnan |
|---|---|---|---|---|
| Python 3.10+ kurulu mu: `python --version` | 🟩 3.14.4 | 🟩 3.14.7 | ⬜ | ⬜ |
| Ortak proje klasörünü (Drive/GitHub) bilgisayara almak | ⬜ | 🟩 | ⬜ | ⬜ |
| Kütüphaneleri kurmak: `python -m pip install -r code/requirements.txt` | 🟩 | 🟩 | ⬜ | ⬜ |
| Doğrulamak: `python -c "import pandas, sklearn, imblearn, seaborn; print('OK')"` | 🟩 pandas 3.1.2, sklearn 1.10.0 | 🟩 aynı sürümler | ⬜ | ⬜ |
| Veriyi okuma testi (`code/` içinde): `python -c "import config, pandas as pd; print(pd.read_csv(config.DATA_PATH).shape)"` → `(1499, 39)` | 🟩 | 🟩 | ⬜ | ⬜ |

💡 **Merve'nin karşılaştığı iki sorun:** (1) VS Code'da "New File", dosyayı o an seçili klasörde oluşturur, bu yüzden önce `code` klasörüne tıklayın. (2) `import config` içeren komutlar terminal `code/` klasöründeyken çalışır.

### 0.1b Ortak dosyalar  _(Merve oluşturdu, 16.12)_
- [x] (Merve) Klasörler: `code/`, `outputs/figures|tables|models`, `report/`
- [x] (Merve) `code/requirements.txt`
- [x] (Merve) `code/config.py`

### 0.2 Önerilen klasör yapısı
Herkesin dosyası aynı yerde olursa `main.py` hepsini tek komutla çalıştırabilir. Teslimde arşivi hazırlamak da kolaylaşır.
```
IDM/
├── YAPILACAKLAR.md        ← bu dosya
├── PROJE_GUNLUGU.md       ← kim ne yaptı, kararlar, durum
├── claude.md              ← genel strateji ve veri bulguları
├── Project_IDM_2026/      ← yönerge + CSV (CSV teslim edilmez!)
├── code/
│   ├── requirements.txt
│   ├── config.py          ← ortak ayarlar (değiştirirken gruba haber verelim)
│   ├── eda.py             ← Ü1
│   ├── preprocessing.py   ← Ü2
│   ├── models.py          ← Ü3
│   ├── evaluation.py      ← Ü4
│   └── main.py            ← hepsini sırayla çalıştırır
├── outputs/
│   ├── figures/           ← tüm grafikler (PNG, 300 dpi)
│   ├── tables/            ← tüm tablolar (CSV)
│   └── models/            ← eğitilmiş modeller (.joblib)
└── report/
    └── (rapor bölüm taslakları + son .docx)
```

### 0.3 Önerilen ortak çalışma alışkanlıkları
Her maddenin yanında neden önerildiği yazıyor. Katılmadığın bir madde olursa konuşalım.
- [ ] **Ortak ayarları `config.py` dosyasından almak:** `DATA_PATH`, `TARGET="Attrition"`, `RANDOM_STATE=42`, `TEST_SIZE=0.2`, `CV_FOLDS=5`, `FIG_DIR`, `TABLE_DIR`, `MODEL_DIR`.
  *Neden:* Biri veri yolunu ya da test oranını değiştirdiğinde herkesin kodu otomatik olarak aynı değeri kullanır.
- [ ] **Rastgele işlemlerde `random_state=RANDOM_STATE` kullanmak.**
  *Neden:* Aynı kodu kim çalıştırırsa çalıştırsın aynı sayılar çıkar. Raporda da tutarsızlık olmaz.
- [ ] **Test setini sadece en sondaki değerlendirmede kullanmak** (önerimiz bunu Adnan'ın yapması). Model seçimi ve ayarı train + CV ile yapılır.
  *Neden:* Test seti modeli seçmek için kullanılırsa skorlar olduğundan iyi görünür (data leakage). Hoca bunu özellikle kontrol edebilir.
- [ ] **Grafikleri kaydetmek:** `plt.savefig(FIG_DIR / "f1_class_dist.png", dpi=300, bbox_inches="tight")`. Dosya adları `f<numara>_<konu>.png` biçiminde. Boyut `figsize=(3.5, 2.5)` civarı.
  *Neden:* IEEE'de sütun genişliği yaklaşık 3,5 inç. Bu boyutta çizilen grafikler rapora küçültülmeden ve okunaklı biçimde girer.
- [ ] **Tabloları CSV olarak kaydetmek:** `df.to_csv(TABLE_DIR / "t1_data_quality.csv", index=False)`
  *Neden:* Rapordaki sayılar doğrudan bu dosyalardan alınır, elle kopyalarken hata yapılmaz.
- [ ] **Grafik ve tablo yazılarını İngilizce yazmak.** *Neden:* Rapor İngilizce.
- [ ] **Başkasının dosyasında değişiklik yapacaksan önce ona haber vermek.**
- [ ] **Çalışma sonunda `PROJE_GUNLUGU.md` dosyasına kısa bir not eklemek.** *Neden:* Diğerleri ne yaptığını sormadan görebilir.

### 0.4 Önerilen fonksiyon adları (arayüz)

Parçaların sorunsuz birleşmesi için aşağıdaki fonksiyon adlarını ve girdi/çıktıları öneriyoruz. Fonksiyonların içini herkes kendi bildiği gibi yazabilir. Adları ya da yapıyı değiştirmek istersen günlüğe yazman yeterli. Diğerleri de kendi kodlarını ona göre uyarlar.

```python
# preprocessing.py  (Ü2)
load_raw(path) -> pd.DataFrame                  # CSV'yi olduğu gibi okur, hiçbir şey silmez
clean(df) -> pd.DataFrame                        # kopya, sabit, kimlik ve türetilmiş sütunları siler, aralık dışı değerleri NaN yapar, hedefi 0/1 yapar
split(df) -> X_train, X_test, y_train, y_test    # stratified, TEST_SIZE, RANDOM_STATE
build_preprocessor(scale=True) -> ColumnTransformer   # imputation + encoding (+ scaling), henüz fit EDİLMEMİŞ
FEATURES_NUM, FEATURES_CAT, FEATURES_ORD         # sütun listeleri

# models.py  (Ü3)
get_model_specs() -> dict[str, tuple[estimator, param_grid]]   # "DecisionTree","RandomForest","NaiveBayes","KNN"
build_pipeline(estimator, balancing="none"|"class_weight"|"smote") -> imblearn Pipeline
tune_all(X_train, y_train, balancing=...) -> dict[str, fitted_best_pipeline], cv_results_df

# evaluation.py  (Ü4)
evaluate_on_test(models: dict, X_test, y_test) -> pd.DataFrame # metrik tablosu
plot_roc_pr(models, X_test, y_test, path)
plot_confusion(model, X_test, y_test, path)
plot_feature_importance(model, path)
threshold_analysis(model, X_train, y_train) -> best_threshold   # CV ile, test KULLANILMADAN
```

**Beklememek için bir fikir:** Affan'ın `clean()` fonksiyonu hazır olana kadar Ertuğrul ve Adnan, `PROJE_GUNLUGU.md` dosyasındaki "geçici veri hazırlama" kodunu kullanabilir. Affan bitirince yalnızca import satırı değişir.

---

> **Aşağıdaki bölümler hakkında:** Her bölümdeki maddeler, o bölümü üstlenen kişiye **yol gösterici öneriler**dir. Veri setinde önceden bulduğumuz sorunlar (`claude.md` Bölüm 2) da maddelerin içine eklendi. Bunları kendin doğrulamanı, farklı sonuç bulursan günlüğe yazmanı öneririz. Tarihler, birbirimizi bekletmemek için önerilen hedeflerdir.

---

## 1. Ü1 – DATASET EXPLORATION & EDA  → `code/eda.py`   🟩🟩🟩🟩🟩 5/5

**Amaç:** Veriyi tanımak, kalite sorunlarını **kanıtlarıyla** ortaya koymak ve Ü2'ye ön işleme kararları için veri sağlamak.
**Önerilen hedef:** Bulgular 17 Aralık öğlene kadar Affan ile paylaşılır (onun kararları bunlara dayanıyor). Rapor metni 18 Aralık.

### 1.1 Genel tanıma   🟩 bitti (16.12)
- [x] (Merve) Satır/sütun sayısı, `df.info()`, `df.describe()` çıktılarını incele
- [x] (Merve) Her sütunu türüne göre sınıflandır: **sayısal sürekli** (Age, MonthlyIncome…), **sıralı/ordinal** (1–4 ölçekleri: JobSatisfaction, Education…), **nominal kategorik** (Department, JobRole…), **ikili** (Gender, OverTime), **kimlik/sabit**. Listeler `code/eda.py` içinde (`COLS_*`), 39/39 kontrolü geçti.
- [x] (Merve) Bu sınıflandırmayı tablo halinde günlüğe yaz. Ü2 bunu doğrudan kullanacak.
- [x] (Merve) Hedef değişkeni tanımla: `Attrition` (Yes = ayrıldı, No = kaldı)

### 1.2 Sınıf dağılımı   🟩 bitti (16.12)
- [x] (Merve) Yes/No sayıları ve yüzdeleri: No 1259 (%84.0), Yes 240 (%16.0)
- [x] (Merve) Çubuk grafik → `f1_class_dist.png`
- [x] (Merve) Rapor için tek cümlelik yorum: "dengesiz, bu yüzden accuracy yanıltıcı olur" (taslak cümle günlükte)

### 1.3 Veri kalitesi (en önemli kısım)   🟩 bitti (17.12)
- [x] (Merve) Sütun bazında eksik değer sayısı ve oranı. `"NaN"` metin olarak mı geliyor, gerçek NaN mı? Kontrol et. **Ek bulgu:** `JobRole` içinde gizli eksik `"<undefined>"` (74 satır), bkz. D15
- [x] (Merve) Eksik değerlerin hedefle ilişkisi: eksik olan ve olmayan satırlarda ayrılma oranı (MCAR mı?). Ki-kare testinde hepsi p > 0.05
- [x] (Merve) `MonthlyIncome` ve `CompensationEstimate` **aynı satırlarda mı** eksik? Kontrol et. Evet, 447 satırın tamamı aynı
- [x] (Merve) Tamamen aynı satırlar: `df.duplicated().sum()`. Ayrıca `EmployeeNumber` tekrarları. 29 satır (26 No, 3 Yes)
- [x] (Merve) Tek değerli (sabit) sütunlar: `df.nunique()` (1.1'de bulundu)
- [x] (Merve) Aykırı değerler: sayısal sütunlar için boxplot ve IQR sınırları. Özellikle `MonthlyIncome` ve `DistanceFromHome` üst uçları. IQR 867 değeri işaretledi, sadece 24'ü hata (sıçrama analizi). Karar: NaN yapılıp doldurulacak (D10)
- [x] (Merve) Mantıksız değerler: `CareerTenure` içindeki negatif ve "-0" değerleri: 16 negatif + 14 "-0". CareerTenure ≈ 2×YearsAtCompany ± 2. Tutarlılık kontrolleri: 0 ihlal
- [x] (Merve) Tüm bulguları **tek tabloda** topla: sorun | sütun | sayı | önerilen çözüm → `t1_data_quality.csv`

### 1.4 Değişkenler arası ilişkiler   🟩 bitti (17.12)
- [x] (Merve) Sayısal değişkenlerin korelasyon ısı haritası → `f2_corr_heatmap.png`
- [x] (Merve) Yüksek korelasyonlu çiftleri listele (|r| > 0.8). Beklenenler: `CareerTenure`–`YearsAtCompany`, `MonthlyIncome`–`JobLevel`, `MonthlyIncome`–`CompensationEstimate`
- [x] (Merve) Kategorik değişkenlere göre ayrılma oranı: OverTime, MaritalStatus, BusinessTravel, JobRole, Department, **DepartmentGroup** → `f3_attrition_by_cat.png` (küçük paneller)
- [x] (Merve) Sayısal değişkenlerin sınıfa göre dağılımı (Age, MonthlyIncome, TotalWorkingYears, **SurveyScore**) → boxplot veya KDE
- [x] (Merve) `SurveyScore` ve `DepartmentGroup` hedefle ilişkili mi? (Beklenti: hayır, yani gürültü)

### 1.5 Çıktılar ve rapor   🟩 bitti (19.12) (1.5a figürler ✔ · 1.5b Introduction ✔ · 1.5c Dataset & EDA ✔)
- [x] (Merve) `eda.py` baştan sona hatasız çalışıyor ve tüm figürleri `outputs/figures/` klasörüne yazıyor. **Rapor figürleri:** `fig1_eda_overview.png`, `fig2_corr_compact.png` + Table I (`t1_data_quality.csv`)
- [x] (Merve) Bulguların özeti günlüğe yazıldı (Ü2 bunu okuyacak). Her alt adımın kaydı + Karar Kaydı D8, D9, D10, D13, D15 + Sonuç Özeti
- [x] (Merve, 18.12) Rapor: **Introduction** taslağı (problem: çalışan kaybının maliyeti, amaç, katkılar), en fazla 0,35 sayfa → `report/01_introduction.md` (205 kelime, kaynaklar [1] Pöppel ve ark. 2026, [2] Kaggle IBM verisi)
- [x] (Merve, 19.12) Rapor: **Dataset & EDA** paragrafı (veri tanımı, dengesizlik, ana bulgular, rapora girecek 1–2 figür), en fazla 0,5 sayfa → `report/02_dataset_eda.md` (326 kelime + Table I + Fig. 1–2 altyazılarıyla)
- [ ] (Merve) Küçük açıklar: Table I kodu 8 satırlık rapor sürümüne güncellensin mi? · 1.4b grafiğine `ax.set_xlim(0, 40)` · Q5 (1.4a–c soruları)

---

## 2. Ü2 – DATA PREPROCESSING  → `code/preprocessing.py`   🟩🟩🟩🟩🟩🟩 6/6

**Amaç:** Veriyi leakage olmadan modele hazır hale getirmek ve her kararı gerekçelendirmek.
**Önerilen hedef:** `clean()` + `split()` 17 Aralık öğleye kadar (Ertuğrul ve Adnan bunlarla çalışacak), `build_preprocessor()` 17 Aralık akşamına kadar.

### 2.1 Split'ten ÖNCE yapılacaklar (`clean()` içinde)
- [x] (Affan) `"NaN"` metinlerini gerçek NaN'a çevir: `pd.read_csv(..., na_values=["NaN"])`
- [x] (Affan) Tamamen aynı satırları sil (beklenen: 29). **Neden split'ten önce?** Aynı satır hem train'e hem test'e düşerse model ezberlediği satırı "tahmin etmiş" görünür.
- [x] (Affan) Sabit sütunları sil: `EmployeeCount`, `Over18`, `StandardHours`
- [x] (Affan) Kimlik sütununu sil: `EmployeeNumber`
- [x] (Affan) Türetilmiş/fazlalık sütunları sil: `CompensationEstimate` (MonthlyIncome'un kopyası, aynı satırlarda eksik), `CareerTenure` (YearsAtCompany ile r≈0.999, geçersiz değerler içeriyor)
- [x] (Affan) Aralık dışı değerleri NaN yap: `MonthlyIncome > 19999`, `DistanceFromHome > 29`. Eşikleri **Ü1'in boxplot/IQR bulgularıyla** gerekçelendir.
- [x] (Affan) Hedefi sayıya çevir: Yes → 1, No → 0
- [x] (Affan) Bu adımlar sırasında **satır silmek dışında** test verisinden bilgi öğrenilmediğini doğrula (sadece sabit kurallar uygulanıyor)

### 2.2 Bölme (`split()`)
- [x] (Affan) `train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)`
- [x] (Affan) Train ve test'te Yes oranının yaklaşık aynı olduğunu yazdırarak kontrol et

### 2.3 Ön işleme pipeline'ı (`build_preprocessor()`), yalnızca train'e fit edilir
- [x] (Affan) Sütun gruplarını tanımla: `FEATURES_NUM`, `FEATURES_ORD`, `FEATURES_CAT` (Ü1'in tablosunu kullan)
- [x] (Affan) Sayısal: `SimpleImputer(strategy="median")` → (scale=True ise) `StandardScaler`
- [x] (Affan) **İleri seviye (önerilen):** `MonthlyIncome` değerini `JobLevel` grubunun medyanıyla dolduran özel bir transformer yaz. Alternatif olarak `KNNImputer` veya `IterativeImputer` kullan. Basit medyan ile karşılaştır ve kararı günlüğe yaz.
- [x] (Affan) Ordinal (1–4, 1–5 ölçekleri): `SimpleImputer(strategy="most_frequent")` ve sayısal olarak bırak (`WorkLifeBalance` burada)
- [x] (Affan) Nominal: `SimpleImputer(strategy="most_frequent")` → `OneHotEncoder(handle_unknown="ignore")`. *(Değişti, D17: eksik JobRole "Unknown" kategorisi oldu.)*
- [x] (Affan) İkili (Gender, OverTime): 0/1 (OneHot `drop="if_binary"` ile de olur)
- [x] (Affan) `ColumnTransformer` olarak döndür. **Fit etme**: fit işlemini Ü3'ün pipeline'ı CV içinde yapacak (leakage önlemi).

### 2.4 Feature relevance (özellik önemi)
- [x] (Affan) **Yalnızca train verisi üzerinde**: mutual information (`mutual_info_classif`) ve kategorikler için chi² testi
- [x] (Affan) `DepartmentGroup` ve `SurveyScore` için skorları göster. Bilgisizlerse sil, kararı ve kanıtı günlüğe yaz.
- [x] (Affan) MI skorlarının çubuk grafiği → `f_feature_relevance.png` (`f4` adı EDA'da kullanıldığı için değişti; raporda yer kalmazsa sadece tablo)

### 2.5 Ablation için ek fonksiyon (Ü4 kullanacak)
- [x] (Affan) `clean_minimal(df)`: sadece hedefi 0/1 yapar ve **hiçbir sütunu/satırı silmez**. *(Değişti, D20: yalnızca kopyalar silinir.)* Böylece "ön işleme yapılmasaydı ne olurdu?" sorusu ölçülebilir.

### 2.6 Doğrulama, çıktılar ve rapor
- [x] (Affan) `python preprocessing.py` çalıştırınca şunlar yazdırılmalı: temizlik öncesi/sonrası şekil, silinen sütunlar, train/test boyutları, sınıf oranları, `build_preprocessor().fit_transform(X_train)` çıktısının şekli, NaN kalmadığı
- [ ] Ön işleme adımları tablosu → `t2_preprocessing_steps.csv` (adım | etkilenen sütun/satır | gerekçe). **Üretilmedi:** Table I ile aynı bilgiyi tekrar ediyordu
- [x] (Affan) Rapor: **Preprocessing** paragrafı, en fazla 0,4 sayfa → `report/03_preprocessing.md`
- [x] (Affan) Rapor: **References** listesi (IEEE stili, `claude.md` Bölüm 10'daki adaylar) → `report/07_references.md`

---

## 3. Ü3 – CLASSIFICATION  → `code/models.py`   ⬜⬜⬜⬜⬜ 0/5

**Amaç:** En az 2 (hedef: 4) algoritmayı **aynı koşullarda** kurmak, ayarlamak ve seçim gerekçelerini yazmak.
**Önerilen hedef:** Eğitilmiş modeller ve CV sonuçları 18 Aralık öğleye kadar (Adnan bunlarla değerlendirme yapacak).

### 3.1 Önerilen algoritmalar ve gerekçeleri (hepsi derste işlendi; yönerge en az 2 istiyor, 4 öneriyoruz, farklı bir seçim de yapılabilir)
- [ ] **Decision Tree:** yorumlanabilir, kural çıkarır, ölçekleme gerekmez. Hafta 5–6.
- [ ] **Random Forest:** ensemble yöntem, DT'nin varyansını azaltır, feature importance verir. Hafta 11.
- [ ] **Naive Bayes** (GaussianNB): hızlı olasılıksal baseline. Hafta 9.
- [ ] **KNN:** mesafeye dayalı, ölçekleme gerektirir, yüksek boyutta zorlanır. Hafta 8.
- [ ] (İsteğe bağlı) Logistic Regression referans model

### 3.2 Pipeline kurulumu
- [ ] `imblearn.pipeline.Pipeline([("prep", build_preprocessor(...)), ("smote", SMOTE()) (opsiyonel), ("clf", model)])`
- [ ] **Neden imblearn Pipeline?** SMOTE sadece eğitim fold'larında çalışır, validation ve test'e sentetik veri karışmaz.
- [ ] Ağaç modelleri için `scale=False`, KNN/LR için `scale=True`

### 3.3 Hiperparametre ayarı
- [ ] `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`
- [ ] `GridSearchCV(..., scoring="f1", refit="f1")`. Ayrıca `scoring` sözlüğü ile recall, precision, roc_auc ve average_precision da kaydedilecek.
- [ ] Örnek ızgaralar (başlangıç noktası olarak; küçük tutarsak hepsi birkaç dakikada biter):
  - DT: `max_depth [3,5,7,10,None]`, `min_samples_leaf [1,5,10,20]`, `criterion ["gini","entropy"]`
  - RF: `n_estimators [200,500]`, `max_depth [None,10,20]`, `min_samples_leaf [1,3,5]`, `max_features ["sqrt",0.5]`
  - NB: `var_smoothing [1e-9,1e-8,1e-7,1e-6]`
  - KNN: `n_neighbors [3,5,7,11,15,21]`, `weights ["uniform","distance"]`, `p [1,2]`
- [ ] **Dengeleme stratejileri:** her model için `none`, `class_weight="balanced"` (DT/RF/LR) ve `smote` çalıştırılır. NB ve KNN'de class_weight olmadığı için `none` ve `smote` yeterli.

### 3.4 Çıktılar
- [ ] CV sonuç tablosu: model | dengeleme | en iyi parametreler | CV F1 (ort ± std) | CV Recall | CV ROC-AUC → `t3_cv_results.csv`
- [ ] Her modelin en iyi pipeline'ı → `outputs/models/<model>_<balancing>.joblib` (`joblib.dump`)
- [ ] Overfitting kontrolü: train skoru ile CV skoru arasındaki fark (özellikle DT için). Günlüğe yaz.
- [ ] En iyi DT'nin ilk 2–3 seviyesini görselleştir (`plot_tree(max_depth=3)`) → `f5_tree.png` (yer kalırsa rapora)
- [ ] `python models.py` tek başına çalışıyor

### 3.5 Rapor
- [ ] **Classification Methods** paragrafı: her algoritma için 1–2 cümle "neden seçildi + nasıl uygulandı (parametre aralıkları, dengeleme)". Teori YOK. En fazla 0,35 sayfa → `report/04_methods.md`
- [ ] **Abstract** (en son, sonuçlar belli olunca): amaç, yöntem, en iyi model ve skoru, 150–200 kelime → `report/00_abstract.md`

---

## 4. Ü4 – MODEL EVALUATION  → `code/evaluation.py`   ⬜⬜⬜⬜⬜ 0/5

**Amaç:** Modelleri **test setinde bir kez** ve doğru metriklerle değerlendirmek, karşılaştırmak ve yorumlamak.
**Önerilen hedef:** 16–17 Aralık'ta fonksiyonlar geçici modellerle hazırlanır. 18 Aralık'ta gerçek sonuçlar alınır, 19 Aralık'ta rapor yazılır.

### 4.1 Hazırlık (Ü3'ü beklemeden)
- [ ] Geçici veri ve basit bir `LogisticRegression` modeli ile bütün fonksiyonları yaz ve test et
- [ ] Ü3 modelleri hazır olduğunda `.joblib` dosyalarından yükle

### 4.2 Metrikler (test seti)
- [ ] Accuracy, Precision, Recall, F1 (pozitif sınıf = Yes), ROC-AUC, PR-AUC (`average_precision_score`), Balanced Accuracy
- [ ] **Baseline:** `DummyClassifier(strategy="most_frequent")`. Accuracy'nin yaklaşık %84 ama Recall'un 0 olduğunu göster. Accuracy'nin neden yanıltıcı olduğunun kanıtı bu.
- [ ] Karşılaştırma tablosu → `t4_test_results.csv` (raporun ana tablosu)

### 4.3 Grafikler
- [ ] Tüm modellerin ROC ve PR eğrileri, tek figürde iki panel → `f6_roc_pr.png`
- [ ] En iyi modelin confusion matrix'i (sayılar ve yüzdeler) → `f7_confusion.png`
- [ ] En iyi modelin feature importance'ı (RF için `feature_importances_` veya `permutation_importance`), top-10 → `f8_importance.png`
- [ ] (İsteğe bağlı) Modeller arası metrik çubuk grafiği

### 4.4 İleri analizler (yüksek not için)
- [ ] **Threshold analizi:** en iyi model için eşik 0.5 yerine F1'i maksimize eden eşik. **Train üzerinde CV ile** seçilir (`cross_val_predict(..., method="predict_proba")`), test'e sadece uygulanır.
- [ ] **Ablation tablosu** → `t5_ablation.csv`, en iyi model türü ile:
  1. `clean_minimal` (ön işleme yok)
  2. `clean` (temizlik var), dengeleme yok
  3. `clean` + class_weight
  4. `clean` + SMOTE
  5. (ops.) + threshold tuning
- [ ] Modeller arası farkın anlamlılığı (ops.): CV fold skorları üzerinden ortalama ± std yazmak yeterli

### 4.5 Rapor
- [ ] **Experimental Results:** deney düzeni (split, CV, metrikler), T4 + T5 tabloları, F6 + F7/F8, sayıları anlatan metin. En fazla 1,1 sayfa → `report/05_results.md`
- [ ] **Discussion and Conclusion:** `claude.md` Bölüm 9'daki 6 soruyu cevapla (en iyi model ve nedeni, accuracy tuzağı, recall/precision dengesi, en etkili değişkenler, ön işlemenin etkisi, sınırlamalar ve gelecek çalışma). En fazla 0,45 sayfa → `report/06_discussion.md`

---

## 5. RAPOR BİRLEŞTİRME (Temsilci + herkes, 19 Aralık)   ⬜⬜⬜⬜ 0/4

- [ ] IEEE Word şablonunu indir (link: `claude.md` Bölüm 1)
- [ ] Başlık (öneri: *"Predicting Employee Attrition under Class Imbalance: A Comparative Study of Tree-Based, Probabilistic and Instance-Based Classifiers"*), 4 yazar: ad-soyad, öğrenci no, bölüm, YTÜ
- [ ] Sırayla bölümleri yerleştir: Abstract → Index Terms → I. Introduction → II. Dataset and Methodology (A. Dataset & EDA, B. Preprocessing, C. Classification Methods) → III. Experimental Results → IV. Discussion and Conclusion → References → Contributions of Group Members and AI Usage Statement
- [ ] Figür ve tablo numaraları ile metin içi atıflar doğru mu ("Fig. 1", "Table I")
- [ ] **Sayfa sayısı ≤ 4** (taşarsa: figür boyutlarını küçült, en az önemli figürü çıkar, metni kısalt)
- [ ] Tüm sayılar `outputs/tables/` içindeki son CSV'lerle birebir aynı mı?
- [ ] **Contributions & AI Usage Statement:** her üyenin somut işi (rol tablosuna göre). AI: Gemini ve ChatGPT (proje planlama, yönerge özeti), Claude (planlama, veri kalitesi analizine rehberlik, kod örnekleri ve açıklamaları; kod ekip tarafından çalıştırıldı ve doğrulandı). **Gerçek kullanıma göre güncellenecek.**
- [ ] Herkes son PDF/Word halini okuyup günlüğe "okudum, onaylıyorum" yazar

---

## 6. TESLİM (Temsilci, 20 Aralık)   ⬜⬜⬜ 0/3

- [ ] `code/main.py` boş bir `outputs/` klasörüyle **baştan sona** çalışıyor ve tüm figür ve tabloları yeniden üretiyor
- [ ] `requirements.txt` güncel
- [ ] Kod dosyalarının başında kısa açıklama, gereksiz/deneme kodları temizlendi
- [ ] `code/README.txt`: nasıl çalıştırılır (`python main.py --data <CSV yolu>`)
- [ ] Arşivin içeriği: `report/<ad>.docx` + `code/` klasörü. **CSV YOK**, `outputs/models/*.joblib` yok.
- [ ] Arşiv adı: `Ad_Soyad_EmployeeAttrition.zip` (temsilcinin adı). Hocadan teyit alındıysa ona göre.
- [ ] online.yildiz.edu.tr'ye **20 Aralık akşamı** yüklendi, yükleme ekran görüntüsü gruba atıldı
- [ ] Günlüğe "TESLİM EDİLDİ" kaydı düşüldü
