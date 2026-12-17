# IDM 2026 Projesi – Claude Yol Haritası

> **Claude için notlar:** Grup **4 kişi**: Ü1 Merve (EDA), Ü2 Affan (Preprocessing), Ü3 Ertuğrul (Classification), Ü4 Adnan (Evaluation). Her oturumda önce `PROJE_GUNLUGU.md` okunur, görev listesi `YAPILACAKLAR.md` dosyasında.
> - **Merve öğretici modu istiyor:** Claude işi doğrudan yapmaz. Adımları anlatır, denenecek kodu verir, Merve çalıştırır ve sonucu yorumlarlar. Diğer üyeler farklı bir çalışma biçimi isteyebilir; bunu onlara sormak gerekir.
> - **Her aşama/alt adım bitince** `PROJE_GUNLUGU.md` (Durum Panosu → İlerleme + İş tablosu + Günlük kaydı) ve `YAPILACAKLAR.md` (genel çubuk + bölüm başlığındaki çubuk + işaretler) güncellenir. Çubuklar 🟩 bitti · 🟨 devam/sıradaki · ⬜ başlamadı · 🟥 engelli. Genel çubuk 20 karelik ve toplam 35 alt adım üzerinden hesaplanır.
> - Bu dosyadaki ve diğer md dosyalarındaki kararlar **öneri** niteliğindedir. Diğer üyeler değiştirebilir. Güncel kararlar için `PROJE_GUNLUGU.md` dosyasındaki Karar Kaydı esas alınır.

> Kaynaklar: `Project_IDM_2026/Project_IDM_2026.docx` (asıl yönerge), `Project_IDM_2026/IBM_HR_Attrition_Modified.csv` (veri), `GEMINI.md` ve `GPT.md` (diğer yapay zekâ önerileri), `courses/` (ders notları).
> Hazırlanma tarihi: 16 Aralık 2026. Son teslim: **21 Aralık 2026, 09:00**. Kalan süre yaklaşık 4,5 gün.

---

## 0. Özet: Bu plan ötekilerden neden farklı?

Gemini ve GPT yönergeyi doğru özetliyor, ama **ikisi de veri setine bakmamış**. GPT bunu açıkça söylüyor, Gemini'nin planı da veri setinden bağımsız. Oysa bu veri seti, orijinal IBM HR Attrition verisinin **kasıtlı olarak bozulmuş** bir versiyonu. Eksik değerler, aykırı değerler, kopya satırlar, türetilmiş (fazlalık) sütunlar ve gürültü sütunları bilerek eklenmiş. Notun en büyük kısmını oluşturan "veri analizi ve ön işlemenin doğruluğu" kriteri, büyük olasılıkla bu tuzakların bulunup **gerekçesiyle** çözülmesini ölçüyor. Bu yüzden plan, veride gerçekten bulunan sorunlar üzerine kuruldu.

---

## 1. Yönergenin zorunlu şartları (kontrol listesi)

- [ ] Grup 4–6 kişi. Raporda tüm üyelerin **ad-soyad ve öğrenci numarası** yer alır.
- [ ] Python ile yapılır (karar verildi).
- [ ] EDA: değişken dağılımları, sınıf dağılımı, değişkenler arası ilişkiler, veri kalitesi.
- [ ] Ön işleme: eksik değer, aykırı değer, kopya kayıt, feature relevance.
- [ ] **En az 2** sınıflandırma algoritması uygulanır ve karşılaştırılır.
- [ ] Uygun metrikler kullanılır, sonuçlar tablo ve grafiklerle sunulur.
- [ ] Yöntemlerin neden seçildiği ve sonuçların ne anlama geldiği **yorumlanır**. Uzun teori anlatılmaz.
- [ ] Rapor Word (.docx) formatında, **IEEE çift sütun**, **en fazla 4 sayfa**.
  Şablon: https://template-selector.ieee.org/secure/templateSelector/downloadTemplate?publicationTypeId=1&titleId=27&articleId=3&fileId=145
- [ ] Bölümler: Abstract, Introduction, Dataset and Methodology, Experimental Results, Discussion and Conclusion, References, **Contributions of Group Members and AI Usage Statement**.
- [ ] AI beyanı: Gemini, ChatGPT ve Claude kullanıldı. Hangi aracın, hangi aşamada, ne amaçla kullanıldığı **dürüstçe** yazılır. ("No generative AI…" cümlesi bu proje için **kullanılamaz**.)
- [ ] Teslim: rapor (.docx) ve kod tek arşivde. **Veri seti arşive konmaz.** Yüklemeyi yalnızca grup temsilcisi online.yildiz.edu.tr üzerinden yapar.
- [ ] Geç teslimde günde 40 puan kesilir.

**Arşiv adı (GPT'nin yakaladığı tutarsızlık):** Yönergenin 3. bölümünde "temsilcinin tam adı + kısa proje başlığı", en sonda ise yalnızca `Group_Representative_Full_Name` yazıyor. İki kuralı birlikte karşılayan güvenli ad: **`Ad_Soyad_EmployeeAttrition.zip`**. Hocaya kısa bir e-posta ile teyit etmek ideal olur.

---

## 2. Veri setinde tespit edilen sorunlar

1499 satır, 39 sütun. Hedef değişken: `Attrition` (Yes/No). Problem: **çalışanın işten ayrılıp ayrılmayacağını tahmin eden ikili sınıflandırma**.

| # | Sorun | Kanıt | Karar |
|---|---|---|---|
| 1 | **Sınıf dengesizliği** | No = 1259, Yes = 240 (%16) | Stratified split + CV. class_weight ve SMOTE karşılaştırması. Ana metrikler: F1, Recall, PR-AUC. Accuracy tek başına kullanılmaz |
| 2 | **Kopya kayıtlar** | 29 satır birebir aynı, `EmployeeNumber` da tekrar ediyor | Split'ten **önce** silinir. Yoksa aynı kişi hem train hem test'e düşer ve skor şişer |
| 3 | Sabit sütunlar | `EmployeeCount`=1, `Over18`=Y, `StandardHours`=80 | Atılır (sıfır varyans) |
| 4 | Kimlik sütunu | `EmployeeNumber` | Atılır (tahmin gücü yok) |
| 5 | **Eksik değer** | `MonthlyIncome` 447 (%30), `DistanceFromHome` 76, `WorkLifeBalance` 75 | MonthlyIncome, `JobLevel` ile r=0.81 ilişkili, bu yüzden JobLevel grubunun medyanıyla doldurulur. Diğerleri medyan/mod ile doldurulur. **Sadece train'e fit edilir** |
| 6 | **Türetilmiş sütun** | `CompensationEstimate` ≈ 1.5×MonthlyIncome (r=0.85) ve **aynı 447 satırda** eksik | Fazlalık. Atılır (doldurmaya da yardımı yok) |
| 7 | **Türetilmiş sütun** | `CareerTenure` ≈ 2×YearsAtCompany (r=0.999). Geçersiz değerler: "-0", -1 | Atılır (multicollinearity ve hatalı değer) |
| 8 | **Gürültü sütunu** | `DepartmentGroup` (A–D): her grupta ayrılma oranı %16 | Mutual information ve chi² ile bilgisiz olduğu gösterilir, atılır |
| 9 | **Gürültü sütunu** | `SurveyScore` (1–100): memnuniyet değişkenleriyle r≈0.01 | Aynı şekilde analiz edilip atılır |
| 10 | **Aykırı değerler** | `MonthlyIncome` > 20.000 olan 10 kayıt (orijinal veride üst sınır 19.999). `DistanceFromHome` > 29 olan 14 kayıt (en yüksek 86) | IQR ile tespit edilir. Gerçek dışı oldukları için NaN yapılıp doldurulur (veya clip). Gerekçesi raporda yazılır |
| 11 | Güçlü sinyaller | OverTime=Yes: %30.5'e karşı %10.3. Single: %25. Travel_Frequently: %25 | EDA'da öne çıkarılır, Discussion'da yorumlanır |

Ek kontrol: `MonthlyIncome` eksik olan satırlarda ayrılma oranı %14.8, olmayanlarda yaklaşık %16. Eksiklik hedefle ilişkili görünmüyor (MCAR'a yakın). Bu, medyan ile doldurmayı haklı çıkarır ve raporda tek cümleyle belirtilir.

---

## 3. Üç kaynağın karşılaştırması ve verilen kararlar

| Konu | Gemini | GPT | **Claude kararı** |
|---|---|---|---|
| Veriye bakıldı mı? | Hayır | Hayır (veri elinde yoktu) | **Evet**. Yukarıdaki 11 bulgu |
| Takvim | 14 Aralık'tan 7 gün (artık geçersiz) | 16–20 Aralık, 5 gün ✔ | 16–20 Aralık. Yükleme **20 Aralık akşamı** |
| Algoritmalar | LR, RF, XGBoost, SVM | DT + RF (en az 2) | **DT, RF, Naive Bayes, KNN** (hepsi derste işlendi). İsteğe bağlı: LR baseline. XGBoost/SVM **yok**, çünkü dersle bağlantıları zayıf ve gerekçelendirmeleri zor |
| Dengesizlik | Yüzeysel | "Dengesizse…" | Merkezî konu: class_weight vs SMOTE (sadece train'de), threshold tuning, PR-AUC |
| Leakage | Split sonrası ölçekleme ✔ | Train'e fit ✔ | ✔ ve ek olarak: **duplicate silme split'ten önce**, tüm adımlar `Pipeline` içinde, SMOTE `imblearn.Pipeline` içinde |
| Model seçimi | GridSearch/CV ✔ | Basit train/test | Stratified 5-fold CV + GridSearch. **Tek ve sabit hold-out test seti** (GPT'nin "aynı test seti" vurgusu ✔) |
| Ön işlemenin etkisi | Soru olarak geçiyor | Yok | **Ablation tablosu**: ham → temiz → dengeleme adımlarının skora etkisi |
| Sayfa bütçesi | "Sınır aşılmasın" | Bölüm bazlı bütçe ✔ | GPT'nin bütçesi uyarlanarak kullanılır (Bölüm 6) |
| Görev dağılımı | 3 alt ekip | 6 kişilik rol tablosu ✔ | GPT'nin rol tablosu temel alınır (Bölüm 7) |
| Arşiv adı | Tek kural | Tutarsızlığı yakaladı ✔ | `Ad_Soyad_EmployeeAttrition.zip` + hocaya teyit |
| AI beyanı | Var | Var | Üç aracın kullanımı da açıkça yazılır |
| Abstract | — | En son yazılır ✔ | En son yazılır |

### Algoritma seçim gerekçeleri (rapora girecek özün taslağı)
- **Decision Tree:** Yorumlanabilir. İK açısından okunabilir kurallar çıkarır ("OverTime=Yes ve StockOptionLevel=0 → risk"). Ölçeklemeye ihtiyaç duymaz. Derinlik/budama ile overfitting kontrolü yapılabilir (Hafta 5–6).
- **Random Forest:** DT'nin varyansını düşüren bir ensemble. Feature importance verir. Karşılaştırmadaki ana model (Hafta 11).
- **Naive Bayes:** Hızlı, olasılıksal ve az parametreli bir baseline. Bağımsızlık varsayımının bu veride ne kadar bozulduğu tartışılabilir (Hafta 9).
- **KNN:** Mesafeye dayalı. Ölçekleme ve one-hot encoding'in etkisini, ayrıca yüksek boyutun zorluğunu göstermek için kullanılır (Hafta 4 ve 8).

---

## 4. Teknik iş akışı (kod)

```
1. Yükle → veri kalitesi raporu (eksik, kopya, sabit, aralık dışı)
2. Duplicate sil (29) → kimlik, sabit ve türetilmiş sütunları at
3. Aralık dışı değerleri NaN yap (MonthlyIncome>19999, DistanceFromHome>29)
4. Stratified train/test = 80/20, random_state=42  (test seti bir kez ayrılır, bir daha dokunulmaz)
5. Pipeline (sadece train'e fit):
     - Imputer: MonthlyIncome ← JobLevel grup medyanı, diğer sayısallar ← medyan, kategorikler ← mod
     - Encoding: binary → 0/1, nominal → one-hot, ordinal (1–4/1–5) → olduğu gibi
     - Scaling: StandardScaler (KNN ve LR için; ağaçlarda etkisiz ama zararsız)
     - (opsiyonel) SMOTE  — imblearn.Pipeline içinde, sadece eğitim fold'larında
6. Feature relevance: mutual information + chi² + RF importance → DepartmentGroup ve SurveyScore'un bilgisizliğini göster
7. Her model için: StratifiedKFold(5) + GridSearchCV, skor = F1 (pozitif sınıf)
8. Test setinde: Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC, confusion matrix
9. Threshold analizi: en iyi model için F1'i maksimize eden eşik (CV üzerinden seçilir, test üzerinden değil)
10. Ablation: ham veri vs temizlenmiş; dengeleme yok vs class_weight vs SMOTE
11. Tüm figürleri (300 dpi) ve tabloları (CSV/LaTeX→Word) outputs/ klasörüne yaz
```

### Klasör yapısı
```
IDM/
├── claude.md
├── code/
│   ├── requirements.txt        # pandas, numpy, scikit-learn, imbalanced-learn, matplotlib, seaborn
│   ├── main.py                 # tek komutla her şeyi üretir:  python main.py --data <csv yolu>
│   ├── eda.py
│   ├── preprocessing.py
│   ├── models.py
│   └── evaluation.py
├── outputs/
│   ├── figures/
│   └── tables/
└── report/
    └── Ad_Soyad_EmployeeAttrition.docx
```
Not: Bilgisayarda pandas kurulu değil. İlk iş `pip install -r requirements.txt` olacak. Veri yolu argüman olarak verilecek, böylece veri seti arşive girmeden de kod çalışır.

---

## 5. Rapora girecek görseller ve tablolar (4 sayfa için seçilmiş)

| # | Görsel/Tablo | Bölüm |
|---|---|---|
| T1 | Veri kalitesi tablosu (sorun, sayı, alınan karar) | Methodology |
| F1 | Sınıf dağılımı + OverTime/MaritalStatus ayrılma oranları (yan yana küçük paneller) | Methodology |
| F2 | Korelasyon ısı haritası (CareerTenure ve CompensationEstimate fazlalığını gösterir) | Methodology |
| T2 | Model karşılaştırma tablosu (CV ortalama ± std ve test skorları) | Results |
| T3 | Ablation tablosu (ön işleme ve dengeleme etkisi) | Results |
| F3 | ROC + PR eğrileri (tüm modeller, tek figür, iki panel) | Results |
| F4 | En iyi modelin confusion matrix'i + top-10 feature importance | Results |

---

## 6. Sayfa bütçesi (GPT'nin önerisi uyarlanarak)

| Bölüm | Alan |
|---|---|
| Başlık, yazarlar (4–6 kişi + numaralar) | 0,25 |
| Abstract + Index Terms | 0,2 |
| Introduction | 0,35 |
| Dataset and Methodology (T1, F1, F2) | 1,2 |
| Experimental Results (T2, T3, F3, F4) | 1,2 |
| Discussion and Conclusion | 0,4 |
| References + Contributions & AI Statement | 0,4 |
| **Toplam** | **4,0** |

---

## 7. Görev dağılımı

> **GÜNCEL (16.12):** Grup 4 kişi, her üye yönergedeki bir ana yapıdan sorumlu. Güncel dağılım `YAPILACAKLAR.md` dosyasındaki "Rol dağılımı" tablosunda. Aşağıdaki 6 kişilik tablo artık geçersiz, sadece referans olarak duruyor.

| Üye | Sorumluluk |
|---|---|
| 1 (temsilci) | Koordinasyon, problem tanımı, Introduction, son format kontrolü ve yükleme |
| 2 | EDA ve grafikler, veri kalitesi analizi (T1, F1, F2) |
| 3 | Ön işleme pipeline'ı, feature relevance |
| 4 | DT + RF modelleri, hiperparametre ayarı |
| 5 | NB + KNN modelleri, ablation, threshold analizi |
| 6 | Results/Discussion yazımı, kaynakça, kodun temiz ortamda test edilmesi |

Katkı beyanı **gerçek** dağılıma göre yazılmalı. Herkes son halini okumalı.

---

## 8. Takvim

| Tarih | İş | Çıktı |
|---|---|---|
| **16 Ara (Çar)** | Görev dağılımı. Ortam kurulumu. Kod iskeleti. EDA ve veri kalitesi analizi | T1, F1, F2 taslağı |
| **17 Ara (Per)** | Ön işleme pipeline'ı. Feature relevance. 4 model + CV + GridSearch. IEEE şablonu indirilir, Introduction ve Dataset yazılmaya başlanır | Ön CV sonuçları |
| **18 Ara (Cum)** | Test değerlendirmesi. Ablation. Threshold analizi. Son figürler. Methodology ve Results taslağı | T2, T3, F3, F4 |
| **19 Ara (Cmt)** | Discussion. Abstract (en son). Kaynakça (IEEE stili). Katkı/AI beyanı. 4 sayfa kontrolü | Raporun tam taslağı |
| **20 Ara (Paz)** | Grup okuması. Kod temiz ortamda baştan çalıştırılır. Zip hazırlanır (veri seti hariç). **Akşam yükleme** | Teslim ✔ |
| 21 Ara 09:00 | Sistem kapanır. Yedek zaman olarak düşünülmemeli | — |

---

## 9. Discussion'da cevaplanacak sorular

1. En iyi model hangisi ve **neden** (RF'nin varyansı azaltması vs DT'nin overfit etmesi; NB'nin bağımsızlık varsayımı; KNN'in yüksek boyutta zorlanması)?
2. Accuracy neden yanıltıcı? "Herkes kalır" diyen model bile %84 accuracy alır.
3. Dengeleme Recall'u ne kadar artırdı, Precision'dan ne kadar götürdü? İK için hangisi daha maliyetli: ayrılacak birini kaçırmak mı, yanlış alarm mı?
4. Ayrılmayı en çok hangi değişkenler etkiliyor (OverTime, gelir/JobLevel, yaş/kıdem, medeni durum, seyahat)? Bunun pratik karşılığı ne?
5. Ön işleme kararlarının etkisi: türetilmiş sütunlar, gürültü ve kopya kayıtlar bırakılsaydı ne olurdu (ablation)?
6. Sınırlamalar: küçük pozitif sınıf (yaklaşık 48 test örneği), eksik gelir verisi, veri setinin sentetik değişiklikleri. Gelecek çalışma: maliyet-duyarlı öğrenme, daha fazla veri, açıklanabilirlik.

---

## 10. Kaynakça adayları (IEEE stili)

- P.-N. Tan, M. Steinbach, A. Karpatne, V. Kumar, *Introduction to Data Mining*, 2nd ed., Pearson, 2019.
- F. Pedregosa et al., "Scikit-learn: Machine learning in Python," *JMLR*, vol. 12, pp. 2825–2830, 2011.
- N. V. Chawla et al., "SMOTE: Synthetic minority over-sampling technique," *JAIR*, vol. 16, pp. 321–357, 2002.
- L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5–32, 2001.
- G. Lemaître, F. Nogueira, C. K. Aridas, "Imbalanced-learn," *JMLR*, vol. 18, no. 17, pp. 1–5, 2017.
- IBM HR Analytics Employee Attrition & Performance veri seti (Kaggle). Ders için değiştirilmiş sürüm.

---

## 11. Açık sorular (gruptan gelecek)

- [ ] Grup üyelerinin ad-soyad ve öğrenci numaraları, temsilci kim?
- [ ] Kod formatı: `.py` (önerilen) mi, `.ipynb` mi, yoksa ikisi birden mi?
- [ ] Arşiv adı için hocaya teyit e-postası atılacak mı?
- [ ] AI beyanında her aracın tam kullanım alanı (planlama: Gemini/GPT/Claude; kodlama: Claude; …).
