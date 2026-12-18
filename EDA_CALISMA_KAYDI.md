# EDA ÇALIŞMA KAYDI – Ü1 (Merve)

> **Bu dosya ne?** 16–17 Aralık 2026'da yapılan Dataset Exploration & EDA çalışmasının tam kaydı. Her adım için şunlar yazılı: **amaç ne**, **neden bu yöntem seçildi**, **ne yapıldı**, **ne bulundu**, **bulgu bize ne verdi ve ne vermedi**, **bulguya göre nasıl ilerlendi**.
>
> **Kimler için?**
> - **Merve:** Raporun Dataset & EDA bölümünü yazarken ve hocanın sorularına hazırlanırken.
> - **Affan (Preprocessing):** Hangi kararın hangi kanıta dayandığını görmek için.
> - **Ertuğrul ve Adnan:** Veriyi ve ayrılma profilini tanımak için.
>
> **Kod:** `code/eda.py`. Çalıştırmak için `cd code` → `python eda.py`. Tüm figür ve tabloları yeniden üretir.
> **İlgili dosyalar:** `PROJE_GUNLUGU.md` (kısa kayıtlar, Karar Kaydı D1–D15), `YAPILACAKLAR.md` (kontrol listesi).
>
> Bu dosyadaki tüm sayılar `python eda.py` çıktısından alınmıştır (17.12.2026).

---

## İÇİNDEKİLER
0. [Tek bakışta özet](#0-tek-bakışta-özet)
1. [Hazırlık: ortam kurulumu](#1-hazırlık-ortam-kurulumu)
2. [Adım 1.1: Veriyi tanıma ve sütun türleri](#2-adım-11--veriyi-tanıma-ve-sütun-türleri)
3. [Adım 1.2: Sınıf dağılımı](#3-adım-12--sınıf-dağılımı)
4. [Adım 1.3a: Eksik değerler](#4-adım-13a--eksik-değerler)
5. [Adım 1.3b: Kopya kayıtlar](#5-adım-13b--kopya-kayıtlar)
6. [Adım 1.3c: Aykırı değerler](#6-adım-13c--aykırı-değerler)
7. [Adım 1.3d: Mantıksız değerler, tutarlılık, Table I](#7-adım-13d--mantıksız-değerler-tutarlılık-table-i)
8. [Adım 1.4a: Korelasyon](#8-adım-14a--korelasyon)
9. [Adım 1.4b: Kategorik değişkenler × Attrition](#9-adım-14b--kategorik-değişkenler--attrition)
10. [Adım 1.4c: Sayısal değişkenler × Attrition](#10-adım-14c--sayısal-değişkenler--attrition)
11. [Adım 1.5a: Rapor figürleri](#11-adım-15a--rapor-figürleri)
12. [Bulguların birbirine bağlanması: akıl yürütme zinciri](#12-bulguların-birbirine-bağlanması-akıl-yürütme-zinciri)
13. [Verilen kararlar (özet)](#13-verilen-kararlar-özet)
14. [Affan, Ertuğrul ve Adnan'a aktarılanlar](#14-affan-ertuğrul-ve-adnana-aktarılanlar)
15. [EDA'nın sınırları: ne vermedi](#15-edanın-sınırları-ne-vermedi)
16. [Öğrenilen yöntemsel dersler](#16-öğrenilen-yöntemsel-dersler)
17. [Üretilen dosyalar](#17-üretilen-dosyalar)
18. [Açık kalanlar: 18.12'de yapılacaklar](#18-açık-kalanlar--1812de-yapılacaklar)
19. [Rapor için hazır İngilizce cümleler](#19-rapor-için-hazır-i̇ngilizce-cümleler)
20. [Yapay zekâ kullanım kaydı (AI Usage Statement için)](#20-yapay-zekâ-kullanım-kaydı-ai-usage-statement-için)

---

## 0. Tek bakışta özet

**Problem:** Bir çalışanın işten ayrılıp ayrılmayacağını (`Attrition`: Yes/No) tahmin eden **ikili sınıflandırma**.
**Veri:** 1.499 satır × 39 sütun. Orijinal IBM HR Attrition verisinin **kasıtlı olarak bozulmuş** bir sürümü.

| Bulgu | Sayı | Karar |
|---|---|---|
| Sınıf dengesizliği | No 1.259 (%84) / Yes 240 (%16) | Accuracy yerine F1 / Recall / PR-AUC |
| Kopya satır | 29 | Train/test ayrımından **önce** sil |
| Sabit sütun | 3 (EmployeeCount, Over18, StandardHours) | Sil |
| Kimlik sütunu | 1 (EmployeeNumber) | Sil |
| Eksik değer | MonthlyIncome 447, CompensationEstimate 447, DistanceFromHome 76, WorkLifeBalance 75 | Doldur (sadece train'e fit) |
| **Gizli eksik değer** | JobRole = `"<undefined>"` 74 | NaN say, doldur |
| Eksiklik hedefle ilişkili mi? | Ki-kare p = 0.16–0.87, hepsi > 0.05 | Hayır, yani basit doldurma yeterli |
| Gerçek aykırı değer (hata) | MonthlyIncome > 19.999: 10 · DistanceFromHome > 29: 14 | NaN yap, doldur |
| Geçersiz değer | CareerTenure negatif/"-0": 30 | Sütun silinecek |
| **Türetilmiş sütun** | CareerTenure ≈ 2×YearsAtCompany (r=0.999) · CompensationEstimate ≈ 1.5×MonthlyIncome (r=1.000) | Sil |
| **Gürültü sütunu** | DepartmentGroup (p=0.999) · SurveyScore (p=0.74) | Sil |
| Mantıksal tutarlılık | 5 kontrol, 0 ihlal | İşlem gerekmiyor |
| En güçlü sinyaller | OverTime (%30.5'e karşı %10.3), JobRole, MaritalStatus, BusinessTravel, kıdem/seviye/maaş | Modellemede beklenen önemli değişkenler |

**Silinecek sütunlar (toplam 8):** EmployeeCount, Over18, StandardHours, EmployeeNumber, CompensationEstimate, CareerTenure, DepartmentGroup, SurveyScore. Geriye 30 özellik ve 1 hedef kalıyor.

---

## 1. Hazırlık: ortam kurulumu

**Amaç:** Dört kişinin aynı kodu aynı sonuçlarla çalıştırabileceği ortak bir ortam kurmak.

**Ne yaptık:**
- Klasör yapısı: `code/`, `outputs/figures`, `outputs/tables`, `outputs/models`, `report/`.
- `code/requirements.txt`: pandas, numpy, scikit-learn, imbalanced-learn, matplotlib, seaborn, joblib.
- `code/config.py`: ortak ayarlar. `DATA_PATH`, `TARGET="Attrition"`, `RANDOM_STATE=42`, `TEST_SIZE=0.2`, `CV_FOLDS=5` ve çıktı klasörleri burada.
  - **Neden?** Veri yolu `Path(__file__)` ile dosyanın kendi konumuna göre bulunuyor, bu sayede kod herkesin bilgisayarında çalışır. `RANDOM_STATE` ise aynı kodu kim çalıştırırsa çalıştırsın aynı sonuçların çıkmasını sağlar.
- Sürümler: Python 3.14.4, pandas 3.1.2, scikit-learn 1.10.0, scipy 1.18.1.

**Karşılaşılan sorunlar ve çözümleri:**
| Sorun | Sebep | Çözüm |
|---|---|---|
| `Could not open requirements file` | VS Code'da "New File", dosyayı seçili klasörde oluşturur. Dosya `IDM/` içine kaydedilmişti | Dosya `code/` içine taşındı |
| `import config` hatası riski | Python modülü bulunduğu klasörde arar | Komutlar `code/` klasöründen çalıştırılıyor |
| Editörde kırmızı çizgi (scipy, config) | Bilgisayarda iki Python var. Editör 3.12'ye (Microsoft Store) bakıyordu, kütüphaneler ise 3.14'e kuruluydu | `.vscode/settings.json` ve `pyrefly.toml` dosyalarına yorumlayıcı yolu ve `search-path=["code"]` eklendi |

**Ders:** Editördeki kırmızı çizgi her zaman kod hatası değildir. Kod terminalde çalışıyorsa sorun büyük ihtimalle editör ayarındadır.

---

## 2. Adım 1.1: Veriyi tanıma ve sütun türleri
`step1_overview()`

**Amaç:** Verinin boyutunu, sütunların türlerini ve ilk bakışta göze çarpan sorunları görmek. Bir de **sütun türleri listesini** çıkarmak, çünkü preprocessing'de hangi sütuna hangi dönüşümün uygulanacağı buna bağlı.

**Neden bu adım?** Hangi sütunun sayı, hangisinin kategori olduğunu bilmeden ne eksik değer doldurma yöntemi seçebiliriz ne de encoding. Ders notları (2_Data_and_DataTypes) nominal, ordinal, interval ve ratio ayrımını yapıyor.

**Ne yaptık:** `df.info()`, `df.describe()` ve her sütun için `dtype`, `n_unique` ve `n_missing` tablosu.

**Bulgular:**
- **Boyut:** 1.499 satır × 39 sütun.
- **Eksik değerler:** MonthlyIncome 447, CompensationEstimate 447, DistanceFromHome 76, WorkLifeBalance 75.
- **Sabit sütunlar (n_unique=1):** EmployeeCount, Over18, StandardHours.
- **Kopya ipucu:** EmployeeNumber n_unique = **1.470 < 1.499**. Yani 29 numara tekrar ediyor.
- **Aykırı değer ipucu:** MonthlyIncome ve DistanceFromHome için max değer %75'lik değerin çok üstünde.
- **Mantıksızlık ipucu:** CareerTenure'ın min değeri −1. Kariyer süresi negatif olamaz.

**Sütun türleri** (`eda.py` → `COLS_*` listeleri; 39/39 sınıflandırıldı, kontrol kodu "eksik/fazla yok" dedi):
| Grup | Sütunlar | Neden bu grup | Önerilen encoding |
|---|---|---|---|
| Kimlik/sabit (4) | EmployeeCount, Over18, StandardHours, EmployeeNumber | Bilgi taşımıyor ya da sadece etiket | Sil |
| İkili (3) | Gender, OverTime, PerformanceRating | 2 değer (PerformanceRating yalnızca 3 ve 4) | Tek 0/1 sütun |
| Nominal (5) | Department, EducationField, JobRole, MaritalStatus, DepartmentGroup | Metin, sırasız, 3+ değer | One-hot |
| Ordinal (9) | **BusinessTravel**, Education, EnvironmentSatisfaction, JobInvolvement, JobLevel, JobSatisfaction, RelationshipSatisfaction, StockOptionLevel, WorkLifeBalance | Sıralı puan ya da seviye | Sıra korunur |
| Sayısal (17) | Age, DailyRate, DistanceFromHome, HourlyRate, MonthlyIncome, MonthlyRate, NumCompaniesWorked, PercentSalaryHike, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager, CompensationEstimate, CareerTenure, SurveyScore | Çok sayıda değer, farkların anlamı var (ratio ölçek) | Ölçekleme (KNN için) |
| Hedef | Attrition | Hiçbir özellik listesine girmez, yoksa data leakage olur | Yes=1 / No=0 |

**Tartışılan ve verilen kararlar:**
- **Age neden sayısal?** 43 farklı değer alıyor, adımlar eşit (1 yıl), sıfır noktası anlamlı (ratio ölçek). Teknik olarak kesikli (discrete) ama sürekli gibi ele alınır.
- **Gender neden ikili, nominal değil?** Ölçek türü olarak nominaldir, ama 2 değeri olduğu için tek bir 0/1 sütunla temsil edilir. Liste, Affan'ın **encoding yöntemini** belirlemek için yapıldı.
- **Department neden nominal?** 3 değer alıyor (R&D, Sales, HR). İlk listede yanlışlıkla ikili grubuna yazılmıştı, düzeltildi.
- **EmployeeNumber neden kimlik?** Bir ölçüm değil, etiket. 1500 numaralı çalışan 750 numaralının "iki katı" değil. İlk listede sayısal grubuna yazılmıştı, düzeltildi.
- **BusinessTravel neden ordinal? (D13, Merve'nin kararı)** Non-Travel < Rarely < Frequently şeklinde doğal bir sıra var. One-hot encoding bu sıra bilgisini kaybettirirdi. Metin olduğu için Affan'ın eşlemeyi elle yapması gerekiyor: 0/1/2. *(Bu karar 1.4b'de veriyle de desteklendi: ayrılma oranı %7.8 → %14.8 → %25.2 şeklinde düzenli olarak artıyor.)*
- **PerformanceRating neden ikili? (D14)** Sadece 3 ve 4 değerleri var.

**Bize ne verdi?** Bir sütun türleri haritası ve 1.3'te incelenecek **beş ipucu**: eksik değerler, sabit sütunlar, kopya kayıtlar, aykırı değerler, negatif değerler.
**Ne vermedi?** İpuçlarının **neden** oluştuğunu ve **ne kadar ciddi** olduklarını göstermedi. Bunlar 1.3'te incelendi.

---

## 3. Adım 1.2: Sınıf dağılımı
`step2_class_distribution()` → `f1_class_dist.png`

**Amaç:** Hedef değişkende sınıfların dengeli olup olmadığını görmek. **Neden önemli?** Hangi değerlendirme metriğinin kullanılacağı ve dengeleme yapılıp yapılmayacağı buna bağlı (ders notu 7_Imbalanced_Classes).

**Bulgular:**
- No **1.259 (%84.0)**, Yes **240 (%16.0)**. Oran yaklaşık **5,2:1**, yani orta düzeyde dengesiz.
- Herkese "No" diyen, hiçbir şey öğrenmemiş bir model bile **accuracy = 0.840** alır, ama hiçbir ayrılanı bulamaz (recall = 0).

**Bize ne verdi?**
- **Metrik kararı (D6):** Accuracy tek başına yanıltıcı. Ana metrikler azınlık sınıfı (Yes) için F1, Recall ve PR-AUC olacak.
- **Dengeleme ihtiyacı:** class_weight, SMOTE ya da eşik ayarı. Ama bu **EDA'nın değil, modellemenin işi**, ve **sadece train verisine** uygulanır. Test seti gerçek dünyayı temsil ettiği için %84/%16 oranında kalmalı.
- **Beklenen sorun:** Model çoğunluk sınıfına yatkın olur, yani recall düşük çıkar.

**Ne vermedi?** Hangi dengeleme yönteminin daha iyi çalışacağını söylemedi. Bunu Ertuğrul ve Adnan deneyerek bulacak.

**Karşılaşılan sorun ve ders:** İlk grafikte yüzdeler ters çubuklara yazılmıştı (No %16, Yes %84). Sebebi: seaborn `countplot`, çubukları verideki **ilk görünme sırasına** göre çiziyor (ilk satır "Yes"), kod ise yüzdeleri "No, Yes" sırasıyla eşliyordu. Çözüm olarak `ax.bar(order, ...)` ile sıra elle verildi ve etiketler isimle (`pct["No"]`) eşlendi. **Ders: Grafikteki her sayıyı terminal çıktısıyla karşılaştır.**

---

## 4. Adım 1.3a: Eksik değerler
`step3a_missing()`

**Amaç:** (1) Hangi sütunlarda kaç eksik var, (2) gizli eksik değer var mı, (3) eksiklik **rastgele mi**? Doldurma yöntemi üçüncü sorunun cevabına bağlı.

**Teori (ders notu 3_Data_Preprocessing):**
- **MCAR:** Eksiklik tamamen rastgele. Basit doldurma güvenli.
- **MAR:** Eksiklik başka bir sütunla ilişkili.
- **MNAR:** Eksiklik değerin kendisiyle ilişkili. Basit doldurma yanıltır.

**Ne yaptık ve neden:**
1. **Metin sütunlarının bütün değerlerini listeledik.** Neden? Eksik değerler bazen `"?"`, `"Unknown"` gibi metinlerle yazılır ve `isna()` bunları görmez.
2. Eksik sayısı ve oranı tablosu çıkardık.
3. **MonthlyIncome ve CompensationEstimate'in kesişimine baktık.** Neden? İkisinde de 447 eksik olması tesadüf mü, yoksa aynı satırlar mı?
4. **Eksik ve dolu satırlarda ayrılma oranlarını karşılaştırdık.** Eksiklik hedefle ilişkili mi?
5. **Ki-kare testi uyguladık.** Gözle görülen farklar istatistiksel olarak anlamlı mı?

**Bulgular:**
| Sütun | Eksik | % | Eksiklerde ayrılma | Dolu olanlarda | Ki-kare p |
|---|---|---|---|---|---|
| MonthlyIncome | 447 | 29.8 | 0.148 | 0.165 | 0.435 |
| CompensationEstimate | 447 | 29.8 | 0.148 | 0.165 | 0.435 |
| DistanceFromHome | 76 | 5.1 | 0.224 | 0.157 | 0.164 |
| WorkLifeBalance | 75 | 5.0 | 0.173 | 0.159 | 0.874 |
| **JobRole (`<undefined>`)** | **74** | **4.9** | 0.203 | 0.158 | 0.389 |

- **🔎 Gizli eksik değer, Merve'nin bulgusu:** JobRole sütununda 74 satırda `"<undefined>"` yazıyor. Bu, ön incelemede gözden kaçmıştı. Dağılımı: R&D 51, Sales 19, HR 4. Department ve JobLevel'e bakarak tahmin edilebilir. **Karar (D15):** `read_csv(..., na_values=["<undefined>"])` ile eksik değer olarak okunacak. Nasıl doldurulacağına Affan karar verecek.
- **MonthlyIncome ∩ CompensationEstimate = 447.** Kesişim her iki kümenin büyüklüğüne eşit olduğu için iki sütun **birebir aynı satırlarda** eksik. Bunun anlamı: CompensationEstimate, MonthlyIncome'dan türetilmiş bir sütun olmalı. Ayrıca eksik maaşları doldurmak için de kullanılamaz, çünkü o da aynı satırlarda eksik.
- **Eksiklik hedefle ilişkisiz:** Tüm p-değerleri 0.05'ten büyük. DistanceFromHome'daki fark (0.224'e karşı 0.157) gözle büyük görünüyor, ama sadece 76 satır var ve test bu farkın şans eseri olabileceğini gösterdi.

**Bize ne verdi?** Basit doldurma (medyan veya mod) **savunulabilir**. Ayrıca bir gizli eksik değer ve bir türetilmiş sütun ipucu bulundu.
**Ne vermedi?**
- Eksikliğin **MCAR olduğunu kanıtlamadı**. Ki-kare testi sadece eksikliğin **hedefle** ilişkisini test eder. Başka sütunlarla ilişkisi (MAR) ayrıca test edilmedi. "MCAR'a yakın" demek doğru, "MCAR'dır" demek değil.
- "p > 0.05" sonucu "ilişki yok" anlamına gelmez, "ilişki olduğuna dair yeterli kanıt yok" anlamına gelir.

**Ders:** Gözle görülen fark ile istatistiksel olarak anlamlı fark aynı şey değildir.

---

## 5. Adım 1.3b: Kopya kayıtlar
`step3b_duplicates()`

**Amaç:** 1.1'deki "1.470 < 1.499" ipucunu doğrulamak.

**Bulgular:**
- **29 satır tamamen aynı.** Tekrar eden EmployeeNumber sayısı da 29, yani her tekrar tam bir kopya satırdan geliyor.
- Kopyaların sınıf dağılımı: **26 No, 3 Yes**.
- Örnekler incelendi. Örneğin 138 numaralı çalışanın iki kaydında da MonthlyIncome = NaN. `duplicated()` eksik değerleri de "aynı" kabul ediyor.

**Karar (D4):** Kopyalar train/test ayrımından **ÖNCE** silinecek.
**Neden?** Aynı satırın bir kopyası eğitim setine, diğeri test setine düşerse model test sırasında **daha önce gördüğü** bir satırı "tahmin etmiş" olur. Test skoru olduğundan iyi çıkar. Buna **data leakage** denir.

**Bize ne verdi?** Temizlik sonrası beklenen satır sayısı **1.470**. Yes sayısı **237** olacak (240 − 3).
**Ne vermedi?** Kopyaların nereden geldiğini (veri birleştirme hatası mı, kasıtlı ekleme mi) söylemiyor. Ama bu, kararımızı değiştirmiyor.

---

## 6. Adım 1.3c: Aykırı değerler
`step3c_outliers()` → `f_outliers_boxplot.png`

**Amaç:** Hangi uç değerlerin **doğal**, hangilerinin **veri hatası** olduğunu ayırmak.

**Yöntem ve gerekçesi:**
1. **IQR kuralı** (ders notu 3_Data_Preprocessing): Q1 − 1.5×IQR ile Q3 + 1.5×IQR sınırlarının dışında kalanlar **aday** aykırı değerlerdir.
2. **Sıçrama analizi:** En büyük 20 değeri sıralayıp kopuk bir sıçrama olup olmadığına baktık. **Neden?** IQR sağa çarpık dağılımlarda doğal yüksek değerleri de işaretler. Doğal bir kuyruk değerler arasında yavaş yavaş uzar, hatalı değerler ise boşluktan sonra birden ortaya çıkar.
3. **Boxplot** ile görsel kontrol yaptık.

**IQR'ın işaretledikleri (toplam 867):**
| Sütun | IQR sayısı | Gerçekte | Gerekçe |
|---|---|---|---|
| TrainingTimesLastYear | 242 | Doğal | Q1=2, Q3=3, IQR çok dar. 0–6 arası eğitim sayısı tamamen normal |
| YearsSinceLastPromotion | 111 | Doğal | Sağa çarpık |
| YearsAtCompany | 108 | Doğal | Uzun kıdemli çalışanlar |
| CompensationEstimate | 85 | Önemsiz | Türetilmiş, silinecek |
| **MonthlyIncome** | 77 | **10'u hata**, 67'si doğal | Sıçrama analizine bakınız |
| CareerTenure | 75 | Önemsiz | Türetilmiş, silinecek |
| TotalWorkingYears | 63 | Doğal | 40 yıllık kariyer gerçekçi |
| NumCompaniesWorked | 55 | Doğal | 0–9 arası |
| YearsInCurrentRole | 22 | Doğal | |
| YearsWithCurrManager | 15 | Doğal | |
| **DistanceFromHome** | 14 | **14'ü de hata** | Sıçrama analizine bakınız |

**Sıçrama analizi:**
- **MonthlyIncome:** …19.926, 19.943, 19.973 → **36.371**, 36.920, … 41.007. Arada 16.000'lik **boş bir aralık** var. Sıçramadan sonra **10 değer**. Orijinal veride maaşın üst sınırı 19.999. 17.000–20.000 arasındaki 67 değer, bıyığa yapışık yoğun bir grup oluşturuyor ve **doğal yüksek maaşlar**.
- **DistanceFromHome:** … 29, 29 → **75**, 75, 79, … 86. 30–74 arasında **hiç değer yok**. Sıçramadan sonra **14 değer**.

**Karar (D10, Merve'nin kararı): Hatalı 24 değer NaN yapılacak, sonra doldurulacak.**
| Seçenek | Neden seçilmedi / seçildi |
|---|---|
| Satırı silmek | ❌ Satırdaki diğer 38 sütunun doğru bilgisi kaybolur. Az olan Yes örneklerinden de kayıp olabilir |
| Sınıra çekmek (clip) | ❌ 41.007'yi 19.999 yapmak **uydurma bir değer** yazmak demek. Gerçek değeri bilmiyoruz |
| **NaN yapıp doldurmak** | ✅ Doğru değeri bilmiyoruz, yani mantıksal olarak bu bir **eksik bilgi**. Diğer eksiklerle aynı pipeline'da, sadece train verisinden öğrenerek doldurulur |

> Merve'nin gerekçesi: *"Veriyi bozmak ya da uydurma bilgiyle yanlış sonuç elde etmek istemiyorum."*

**Bize ne verdi?** IQR'ın işaretlediği 867 değerden sadece **24'ü** gerçek hata. Diğerlerine dokunulmayacak.
**Ne vermedi?** Hatalı değerlerin **gerçek değerini** vermedi. *(1.4a'da ilginç bir şey ortaya çıktı: CompensationEstimate gerçek maaştan hesaplandığı için gerçek değeri yaklaşık olarak geri hesaplamak mümkün olabilirdi. Ama CompensationEstimate silineceği için bu yola girilmedi. Doldurma yöntemiyle tutarlı kalmak daha temiz bir çözüm.)*

**Ders:** IQR bir **aday listesi** verir, karar vermez. Kararı dağılımın şekli ve alan bilgisi birlikte verir. IQR'a körü körüne güvenseydik yüzlerce gerçek veriyi silmiş olurduk.

---

## 7. Adım 1.3d: Mantıksız değerler, tutarlılık, Table I
`step3d_logic_and_summary()` → `t1_data_quality.csv`

**Amaç:** (1) CareerTenure'daki negatif değerleri anlamak. (2) Sütunlar arası **mantıksal çelişkileri** aramak. Neden? Bazı hatalar tek tek bakınca normal görünür, ama iki değer birbiriyle çelişir. (3) 1.3'ün tüm bulgularını tek bir tabloda toplamak.

**Ne yaptık:**
- CareerTenure'ı **metin olarak** okuduk. **Neden?** pandas `"-0"` metnini sayıya, yani 0'a çeviriyor ve bu bilgi kayboluyor.
- 5 mantıksal kontrol yaptık: YearsAtCompany ≤ TotalWorkingYears; YearsInCurrentRole / YearsWithCurrManager / YearsSinceLastPromotion ≤ YearsAtCompany; Age − TotalWorkingYears ≥ 14.

**Bulgular:**
- CareerTenure: **16 negatif (−1) + 14 "-0" = 30 geçersiz değer.** Negatif değerli satırların **hepsinde YearsAtCompany = 0**.
- İlişki: **CareerTenure ≈ 2 × YearsAtCompany + küçük bir sapma (−2…+2).** Satırların 873'ünde fark tam 0, 607'sinde ±1. Negatif değerler, 2×0 hesabına −1 sapma eklenmesinden çıkıyor.
- Mantıksal kontroller: **0 ihlal.**

**Bize ne verdi?** CareerTenure **türetilmiş ve bozulmuş bir kopya**, yeni bilgi taşımıyor. Tutarlılık kontrollerinden "temiz" sonucu çıktı. Bu da bir bulgu: analizin kapsamlı olduğunu gösteriyor.
**Ne vermedi?** Mantıksal kontroller sadece **bizim aklımıza gelen** kuralları test eder. Hiç düşünmediğimiz bir çelişki varsa yakalanmaz.

**Table I** (`outputs/tables/t1_data_quality.csv`, rapor başlığı önerisi: *"Data quality issues in the raw dataset (1,499 records)"*): 14 satır. Duplicate, constant, identifier, **derived, noise**, 4 missing, hidden missing, 2 out-of-range, invalid ve consistency satırlarından oluşuyor. Sayılar koddan hesaplanıyor. Yalnızca derived/noise satırlarındaki kanıt değerleri (r = 0.999, χ² p = 0.999, Mann-Whitney p = 0.74) 1.4a–c çıktılarından elle yazıldı. *(18.12 güncellemesi: derived ve noise satırları eklendi, "See Sec. 1.4" yazan iki hücre "Attribute dropped (derived)" olarak düzeltildi.)*

---

## 8. Adım 1.4a: Korelasyon
`step4a_correlation()` → `f2_corr_heatmap.png`

**Amaç:** 1.3'te şüphelendiğimiz türetilmiş sütunları **sayıyla kanıtlamak** ve fazlalık taşıyan (multicollinear) sütunları bulmak.

**Teori (ders notu 4_Similarity_Dissimilarity):** Pearson r, doğrusal ilişkiyi −1 ile +1 arasında ölçer. |r| > 0.8 ise iki sütun büyük ölçüde aynı bilgiyi taşıyor demektir. ⚠️ Pearson **aykırı değerlere duyarlıdır**.

**Ne yaptık:** 25 sayısal ve ordinal sütunun korelasyon matrisini çıkardık, en güçlü 12 çifti listeledik, aykırı değerler dahil ve hariç korelasyonu karşılaştırdık, iki maaş sütununun oranına baktık.

**En güçlü çiftler:**
| Çift | r | Tür |
|---|---|---|
| YearsAtCompany – CareerTenure | **0.999** | ❌ Türetilmiş |
| CompensationEstimate – JobLevel | **0.954** | ❌ Türetilmişin yan etkisi |
| MonthlyIncome – CompensationEstimate | 0.849 (**aykırılar hariç 1.000**) | ❌ Türetilmiş |
| MonthlyIncome – JobLevel | 0.813 | ✅ Doğal (seviye arttıkça maaş artar) |
| TotalWorkingYears – JobLevel | 0.781 | ✅ Doğal |
| YearsAtCompany – YearsWithCurrManager | 0.773 | ✅ Doğal |
| YearsAtCompany – YearsInCurrentRole | 0.761 | ✅ Doğal |
| Age – TotalWorkingYears | 0.677 | ✅ Doğal |

**Kilit bulgular:**
1. **Pearson'un aykırı değer hassasiyeti:** 1.042 satırdan yalnızca 10'u, MonthlyIncome–CompensationEstimate korelasyonunu **1.000'dan 0.849'a** düşürüyor.
2. **CompensationEstimate ≈ 1.5 × MonthlyIncome.** Normal satırlarda oran ortalama 1.50 (1.26–1.75 arası).
3. **🔎 1.3c kararının ikinci kanıtı:** O 10 aykırı satırda oran **0.09–0.68**. CompensationEstimate kişinin **gerçek** maaşından hesaplanmış, MonthlyIncome ise sonradan bozulmuş. Böylece aykırı değerlerin hata olduğu **birbirinden bağımsız iki yöntemle** doğrulandı: sıçrama analizi ve oran analizi.

**Karar (D8 ✅):** CareerTenure ve CompensationEstimate **silinecek**. **Neden?** Tutulurlarsa model aynı bilgiyi iki kez görür (multicollinearity). Bu durum özellikle değişkenlerin birbirinden bağımsız olduğunu varsayan **Naive Bayes'i** bozar. Üstelik CareerTenure 30 geçersiz değer içeriyor.

**Doğal yüksek korelasyonlar (örneğin 0.77) neden silinmiyor?** Anlamları farklı iki gerçek ölçüm. Birbirlerini etkiliyorlar ama biri diğerinin formülle hesaplanmış hali değil.

**Bize ne verdi?** Türetilmiş sütunlar için sayısal kanıt ve aykırı değer kararı için ikinci bir kanıt.
**Ne vermedi?**
- Pearson **sadece doğrusal** ilişkiyi ölçer. Doğrusal olmayan ilişkileri göstermez.
- Korelasyon hedefle (Attrition) olan ilişkiyi göstermez, sadece özelliklerin kendi aralarındaki ilişkiyi gösterir. Hedefle ilişki 1.4b ve 1.4c'de incelendi.
- MonthlyIncome–JobLevel gibi doğal yüksek korelasyonlar da bir miktar multicollinearity yaratır. Bunlara dokunmadık. Modellerin buna duyarlılığı Ertuğrul ve Adnan'ın gözlemleyeceği bir konu.

---

## 9. Adım 1.4b: Kategorik değişkenler × Attrition
`step4b_categorical()` → `f3_attrition_by_cat.png`, `t_eda_categorical_chi2.csv`

**Amaç:** Hangi kategorik değişkenin ayrılmayla ilişkili olduğunu ve hangi grupların daha riskli olduğunu bulmak. Ayrıca DepartmentGroup'un gürültü olup olmadığını test etmek.

**Yöntem:** Her kategori için ayrılma oranı ve **ki-kare bağımsızlık testi** (H0: değişken ile Attrition birbirinden bağımsız).

**Bulgular (p-değerine göre sıralı):**
| Değişken | p | En yüksek oran | En düşük oran | Fark |
|---|---|---|---|---|
| **OverTime** | 1.9e-21 | Yes **%30.5** | No %10.3 | 20.2 |
| **JobRole** | 7.5e-14 | Sales Representative **%37.0** | Research Director %2.5 | 34.5 |
| **MaritalStatus** | 7.1e-11 | Single **%25.4** | Divorced %9.9 | 15.5 |
| **BusinessTravel** | 1.8e-06 | Frequently **%25.2** | Non-Travel %7.8 | 17.3 |
| Department | 0.0030 | Sales %20.7 | R&D %13.7 | 7.0 |
| EducationField | 0.0032 | HR / Technical %25.0 | Other %13.1 | 11.9 |
| Gender | 0.236 | Male %17.0 | Female %14.5 | 2.4 |
| **DepartmentGroup** | **0.999** | B %16.3 | C %15.9 | **0.4** |
| PerformanceRating | 1.000 | 4: %16.2 | 3: %16.0 | 0.2 |

**Yorum:**
- Fazla mesai, ayrılma riskini yaklaşık **3 katına** çıkarıyor.
- BusinessTravel'da **düzenli bir artış** var (7.8 → 14.8 → 25.2). Bu, D13'ü (ordinal) veriyle destekliyor.
- **DepartmentGroup = gürültü (D9).** Dört grubun oranı da genel ortalamaya (%16) eşit, p = 0.999. Ayrıca bir anlamı da yok, çünkü gerçek Department sütunu zaten var.
- Gender ve PerformanceRating tek başlarına anlamsız. Ama **gerçek** değişkenler oldukları için otomatik olarak silinmiyorlar. Karar Affan'ın feature relevance analizine bırakıldı.

**Karşılaşılan sorun ve ders:** Panellerin x eksenleri farklı ölçekteydi. DepartmentGroup çubukları dolu görünüp yüksek bir oran varmış izlenimi veriyordu. Çözüm: `ax.set_xlim(0, 40)`. *(Bu satır henüz eklenmedi, Bölüm 18'e bakınız.)* **Ders: Karşılaştırılacak paneller ortak eksende olmalı.**

**Bize ne verdi?** Ayrılmayla en güçlü ilişkili kategorik değişkenler ve gürültü sütununun kanıtı.
**Ne vermedi?**
- Testler **tek değişkenli**. Değişkenlerin birbirleriyle etkileşimini göstermez. Örneğin "bekâr ve fazla mesai yapan" bir çalışanın riski ayrıca incelenmedi.
- **İlişki, nedensellik değildir.** Fazla mesainin ayrılmaya **neden olduğunu** söyleyemeyiz, sadece birlikte görüldüklerini söyleyebiliriz.
- **Çoklu test sorunu:** 9 test yapıldı. Bazılarının şans eseri anlamlı çıkma olasılığı var. Ancak en güçlü sonuçlar (p < 10⁻⁵) Bonferroni gibi katı bir düzeltmeden sonra da anlamlı kalır. Sınırda olanlar ise (Department, EducationField p ≈ 0.003) dikkatle yorumlanmalı.

---

## 10. Adım 1.4c: Sayısal değişkenler × Attrition
`step4c_numeric()` → `f4_numeric_by_class.png`, `t_eda_numeric_mannwhitney.csv`

**Amaç:** Ayrılanlarla kalanlar arasında sayısal ve ordinal değişkenlerde fark olup olmadığını görmek. Ayrıca SurveyScore'un gürültü olup olmadığını test etmek.

**Yöntem ve gerekçesi:** **Mann-Whitney U testi** ve **medyan karşılaştırması.** **Neden t-testi değil?** Maaş ve kıdem sağa çarpık, ordinal sütunlar 1–4 puan. t-testinin normal dağılım varsayımı sağlanmıyor. Mann-Whitney sıralamalara dayanır ve aykırı değerlere dayanıklıdır. D10'daki hatalı 24 değer, analiz kopyasında NaN yapıldı.

**Bulgular (medyan Yes / No):**
| Değişken | Ayrılan | Kalan | p |
|---|---|---|---|
| TotalWorkingYears | **7** | 10 | 1.9e-13 |
| JobLevel | **1** | 2 | 8.1e-13 |
| YearsAtCompany | **3** | 5 | 2.4e-12 |
| StockOptionLevel | **0** | 1 | 3.4e-11 |
| YearsInCurrentRole | 2 | 3 | 3.7e-11 |
| MonthlyIncome | **3.102** | 5.204 | 4.8e-11 |
| YearsWithCurrManager | 2 | 3 | 1.3e-10 |
| Age | **32** | 36 | 2.5e-10 |
| JobInvolvement, JobSatisfaction, EnvironmentSatisfaction | (medyan aynı, dağılım farklı) | | 10⁻⁴–10⁻⁶ |
| DistanceFromHome | 9 | 7 | 0.002 |
| **Anlamsız:** SurveyScore **0.74**, HourlyRate 0.78, MonthlyRate 0.57, PercentSalaryHike 0.29, NumCompaniesWorked 0.26, Education 0.20, RelationshipSatisfaction 0.11, YearsSinceLastPromotion 0.07, TrainingTimesLastYear 0.06 | | | > 0.05 |

**Ayrılan çalışanın profili:** daha **genç**, kariyerinin **başında**, **giriş seviyesinde**, **düşük maaşlı**, **hisse opsiyonu olmayan**, şirkete **yeni** katılmış ve memnuniyeti daha **düşük** biri. Kısacası şirkete henüz "bağlanmamış" bir çalışan.

**SurveyScore = gürültü (D9 ✅):** p = 0.74, medyanlar 54 ve 51, kutular neredeyse aynı. Memnuniyet değişkenleriyle de ilişkisi yok (r ≈ 0.01). Anlamı belirsiz.

**Önemli bir ayrım: p > 0.05 çıkan her sütun silinmez.**
- **SurveyScore ve DepartmentGroup:** Anlamları belirsiz, sonradan eklenmiş sütunlar. İstatistik de bunu doğruluyor. **İki ayrı gerekçe** olduğu için siliniyorlar.
- **HourlyRate, NumCompaniesWorked vb.:** **Gerçek** çalışan özellikleri. Tek başlarına anlamsız olsalar da başka değişkenlerle birlikte işe yarayabilirler. Karar Affan'ın MI analizine ve model sonuçlarına bırakıldı.
- **Kural:** Bir sütunu silmek için "tek başına anlamsız" olması yetmez. Ya **bilgi taşımadığı** (sabit, kopya) ya da **gerçek bir anlamı olmadığı** gösterilmeli.

**Bize ne verdi?** Ayrılma profili ve gürültü sütununun ikinci kanıtı.
**Ne vermedi?**
- Grafik türünün sınırı: Boxplot, az değerli ordinal sütunlarda farkı göstermiyor. StockOptionLevel p = 3.4e-11 gibi çok anlamlı bir sonuca rağmen iki kutu aynı görünüyor. Bu tür sütunlar için seviye başına ayrılma oranı grafiği daha uygun.
- Yine tek değişkenli testler, etkileşimler incelenmedi. Çoklu test notu burada da geçerli.
- Profildeki değişkenler birbiriyle ilişkili (yaş, kıdem, seviye, maaş). Bunların bağımsız etkilerini EDA ayırt edemez, bunu modeller gösterecek.

---

## 11. Adım 1.5a: Rapor figürleri
`step5_report_figures()` → `fig1_eda_overview.png`, `fig2_corr_compact.png`

**Amaç:** 4 sayfalık IEEE raporuna sığacak, en önemli mesajı tek bakışta veren figürler hazırlamak.

**Neden ayrı figürler?** Keşif grafikleri (`f*`) analiz yapmak için hazırlanmıştı: büyük ve ayrıntılı. Rapor figürleri (`fig*`) ise okuyucuya mesaj vermek için: küçük ve sade, IEEE tek sütun genişliğinde (3,5 inç).

| Figür | İçerik | Mesaj |
|---|---|---|
| **Fig. 1** | (a) sınıf dağılımı 1259/240 · (b) OverTime %10'a karşı %30 · (c) MaritalStatus %10/%13/%25 · (d) BusinessTravel %8/%15/%25 | Veri dengesiz. En güçlü kategorik risk faktörleri bunlar |
| **Fig. 2** | 10 sütunluk korelasyon ısı haritası, değerler yazılı | Türetilmiş sütunlar (1.00, 0.95, 0.85) ve gürültü (SurveyScore ≈ 0) |
| **Table I** | `t1_data_quality.csv` | Veri kalitesi sorunları ve alınan kararlar |

**Uygulanan dersler:** Sıra isimle sabitlendi (`reindex(order)`, 1.2'deki hatanın kalıcı çözümü). Karşılaştırılan paneller ortak ölçekte (`set_ylim(0, 40)`, 1.4b'deki ders). Panellere (a)–(d) etiketleri eklendi, böylece metinde belirli bir panele atıf yapılabilir.

---

## 12. Bulguların birbirine bağlanması: akıl yürütme zinciri

EDA'yı değerli kılan, bulguların birbirini **doğrulaması**. Her adım, bir öncekinin bıraktığı soruyu cevapladı:

```
1.1  EmployeeNumber n_unique 1470 < 1499 ─────────────────→ 1.3b  29 kopya ✔
1.1  MonthlyIncome & CompensationEstimate: ikisi de 447 eksik ─→ 1.3a  aynı satırlar ✔ → türetilmiş şüphesi
1.1  max ≫ %75 (MonthlyIncome, DistanceFromHome) ──────────→ 1.3c  sıçrama: 10 + 14 hata ✔
1.1  CareerTenure min = −1 ────────────────────────────────→ 1.3d  30 geçersiz, ≈ 2×YearsAtCompany
1.3a türetilmiş şüphesi ───────────────────────────────────→ 1.4a  r = 1.000 (aykırılar hariç) ✔
1.3c "10 maaş değeri hatalı" ──────────────────────────────→ 1.4a  oran 1.5 → 0.09–0.68 (ikinci kanıt) ✔
1.3d CareerTenure ≈ 2×YAC ─────────────────────────────────→ 1.4a  r = 0.999 ✔
D9   DepartmentGroup, SurveyScore gürültü şüphesi ─────────→ 1.4b  p = 0.999 ✔ / 1.4c  p = 0.74 ✔
D13  BusinessTravel ordinal ───────────────────────────────→ 1.4b  düzenli artış 7.8 → 14.8 → 25.2 ✔
1.2  dengesizlik → ayrılan profili? ───────────────────────→ 1.4b+c  genç, giriş seviyesi, düşük maaş, fazla mesai
```

**Birleşik yorum (Discussion için):** Ayrılma; iş yükü yüksek (fazla mesai, sık seyahat), ama ücret ve bağlılık mekanizmaları zayıf (düşük maaş, hisse opsiyonu yok, kısa kıdem) olan **genç ve giriş seviyesindeki** çalışanlarda yoğunlaşıyor. Sales Representative rolü (%37) bu profilin tipik örneği.

---

## 13. Verilen kararlar (özet)

Ayrıntılar `PROJE_GUNLUGU.md` → Karar Kaydı bölümünde.

| # | Karar | Dayandığı kanıt | Durum |
|---|---|---|---|
| D4 | Kopyalar split'ten önce silinsin | 29 kopya (1.3b) | 💡 Öneri |
| D6 | Ana metrik F1 / Recall / PR-AUC | Baseline accuracy 0.840 (1.2) | 💡 Öneri |
| D8 | 8 sütundan 6'sı: sabit (3), kimlik (1), türetilmiş (2) silinsin | n_unique = 1; r = 0.999 / 1.000 | ✅ Doğrulandı |
| D9 | DepartmentGroup, SurveyScore silinsin | p = 0.999 / 0.74, anlamları belirsiz | ✅ Doğrulandı |
| D10 | 24 hatalı değer NaN yapılıp doldurulsun | Sıçrama + oran analizi | ✅ Merve'nin kararı |
| D12 | Sütun türleri `COLS_*` listelerine göre | 1.1 | 💡 Öneri |
| D13 | BusinessTravel ordinal (0/1/2) | Doğal sıra + düzenli artış | ✅ Merve'nin kararı |
| D14 | PerformanceRating ikili | Sadece 3 ve 4 değerleri | 💡 Öneri |
| D15 | `<undefined>` = eksik değer | 74 gizli eksik (1.3a) | ✅ Merve'nin bulgusu |

---

## 14. Affan, Ertuğrul ve Adnan'a aktarılanlar

### Affan (Preprocessing): `clean()` için tam liste
1. `read_csv(..., na_values=["<undefined>"])` (D15)
2. `drop_duplicates()`: **split'ten önce** (D4). Sonuç olarak 1.470 satır kalacak.
3. Sil: EmployeeCount, Over18, StandardHours, EmployeeNumber, CompensationEstimate, CareerTenure, DepartmentGroup, SurveyScore (D8, D9). Sonuç olarak 30 özellik kalacak.
4. `MonthlyIncome > 19999` ve `DistanceFromHome > 29` → NaN (D10).
5. Attrition: Yes → 1, No → 0.
6. BusinessTravel: Non-Travel → 0, Travel_Rarely → 1, Travel_Frequently → 2 (D13).
7. Doldurma (pipeline içinde, sadece train'e fit): eksiklik hedefle ilişkisiz (p > 0.05), yani medyan/mod yeterli. İsteğe bağlı: MonthlyIncome'u JobLevel'e göre (r = 0.81), JobRole'ü Department ve JobLevel'e göre doldurmak.
8. Encoding: ikili → 0/1, nominal → one-hot, ordinal → olduğu gibi (D12).
9. Feature relevance (MI): HourlyRate, MonthlyRate, PercentSalaryHike, NumCompaniesWorked, Education, RelationshipSatisfaction, Gender ve PerformanceRating tek başlarına anlamsız çıktı. Bunları tutup tutmamak senin kararın.

### Ertuğrul (Classification)
- Dengesizlik 5,2:1. Dengeleme (class_weight veya SMOTE) **sadece train fold'larında** yapılmalı.
- Türetilmiş sütunlar silindiği için Naive Bayes'in bağımsızlık varsayımı daha az ihlal ediliyor. Ama doğal korelasyonlar (MonthlyIncome–JobLevel 0.81 vb.) hâlâ var.
- KNN için ölçekleme şart: maaş binlerle, puanlar 1–4 arasında ölçülüyor.

### Adnan (Evaluation)
- Baseline accuracy **0.840** (herkese "No"). Her model bunu F1 ve recall açısından geçmeli.
- Feature importance sonuçlarını EDA sıralamasıyla karşılaştır: OverTime, JobRole, MaritalStatus, BusinessTravel / TotalWorkingYears, JobLevel, YearsAtCompany, StockOptionLevel, MonthlyIncome, Age.
- Test setinde beklenen Yes sayısı yaklaşık 47 (1.470 × 0.2 × 0.161). Küçük bir sayı, bu yüzden skorlarda dalgalanma olabilir. Discussion'da bir sınırlılık olarak belirtilmeli.

---

## 15. EDA'nın sınırları: ne vermedi

1. **Tek değişkenli analiz:** Tüm testler değişkenleri tek tek inceledi. Etkileşimler (örneğin bekâr ve fazla mesai yapan) incelenmedi.
2. **İlişki, nedensellik değildir:** "Fazla mesai ayrılmaya neden olur" diyemeyiz.
3. **MCAR kanıtlanmadı:** Sadece eksikliğin hedefle ilişkisi test edildi.
4. **Pearson sadece doğrusal ilişkiyi ölçer**, doğrusal olmayan ilişkiler görünmez.
5. **Çoklu test:** 9 ki-kare ve 25 Mann-Whitney testi yapıldı. Sınırda kalan p-değerleri (≈ 0.003–0.05) dikkatle yorumlanmalı.
6. **EDA tüm veri üzerinde yapıldı.** Betimleyici analiz için bu kabul edilebilir. Ama **doldurma değerleri gibi veriden öğrenilen hiçbir şey** EDA'dan modele aktarılmayacak, Affan'ın pipeline'ı bunları sadece train verisinden öğrenecek. Aykırı değer eşikleri (19.999 / 29) ise veriden öğrenilmiş istatistikler değil, **sabit kurallar**. Sıçrama ve alan bilgisine dayanıyorlar.
7. **Gizli veri sorunları:** Sadece aradığımız sorunları bulabildik. Örneğin sayısal sütunlarda başka bir gizli kodlama ihtimali (999 gibi) ayrıca aranmadı. Ancak 1.3c'deki min/max değerleri böyle bir şey olmadığını gösteriyor.

---

## 16. Öğrenilen yöntemsel dersler

1. **Grafikteki her sayıyı terminal çıktısıyla karşılaştır.** (1.2: ters yüzdeler)
2. **Metin sütunlarının tüm değerlerine bak.** `isna()` gizli eksik değerleri görmez. (1.3a: `<undefined>`)
3. **Gözle görülen fark ile istatistiksel olarak anlamlı fark aynı şey değildir.** (1.3a: DistanceFromHome)
4. **IQR aday gösterir, kararı veri ve alan bilgisi verir.** 867 adaydan 24'ü hata. (1.3c)
5. **Bilmediğin değeri uydurma, eksik olarak işaretle.** (1.3c: NaN kararı)
6. **Pearson aykırı değerlere çok duyarlıdır.** 10 satır, r'yi 1.00'dan 0.85'e düşürdü. (1.4a)
7. **Bir bulguyu iki bağımsız yöntemle doğrula.** Sıçrama analizi ve oran analizi. (1.3c + 1.4a)
8. **Karşılaştırılan panellerde eksen ortak olmalı.** (1.4b)
9. **Grafik türünü veri türüne göre seç.** Boxplot, az değerli ordinal sütunlarda işe yaramıyor. (1.4c)
10. **"Tek başına anlamsız" olmak silmek için yeterli değil.** (1.4c)
11. **"Sorun yok" sonucu da bir bulgudur.** 0 ihlal. (1.3d)

---

## 17. Üretilen dosyalar

| Dosya | Adım | Rapora girecek mi? |
|---|---|---|
| `code/eda.py` | Tümü | Kod teslim edilecek |
| `outputs/figures/f1_class_dist.png` | 1.2 | Hayır (Fig. 1a içinde) |
| `outputs/figures/f_outliers_boxplot.png` | 1.3c | Hayır (yer kalırsa) |
| `outputs/figures/f2_corr_heatmap.png` | 1.4a | Hayır (25×25, çok büyük) |
| `outputs/figures/f3_attrition_by_cat.png` | 1.4b | Hayır (Fig. 1 içinde) |
| `outputs/figures/f4_numeric_by_class.png` | 1.4c | Hayır (yer kalırsa) |
| **`outputs/figures/fig1_eda_overview.png`** | 1.5a | ✅ **Fig. 1** |
| **`outputs/figures/fig2_corr_compact.png`** | 1.5a | ✅ **Fig. 2** |
| **`outputs/tables/t1_data_quality.csv`** | 1.3d | ✅ **Table I** |
| `outputs/tables/t_eda_categorical_chi2.csv` | 1.4b | Affan (feature relevance) |
| `outputs/tables/t_eda_numeric_mannwhitney.csv` | 1.4c | Affan (feature relevance) |

---

## 18. Açık kalanlar: 18.12'de yapılacaklar

- [ ] **1.4a–c sorularını detaylı incelemek ve cevaplamak** (PROJE_GUNLUGU → Q5). Bu dosyadaki 8–10. bölümler cevapların özetini içeriyor. Kendi yorumunla karşılaştır.
- [ ] **1.4b grafiğine `ax.set_xlim(0, 40)` eklemek.** `step4b_categorical` içinde, `ax.axvline(...)` satırının altına.
- [x] (18.12) **1.5b:** `report/01_introduction.md`, İngilizce, 180–220 kelime. Yapı: bağlam → problem → amaç → katkılar. Kaynak önerisini (SHRM / Allen 2008) kullanmadan önce kendin doğrula.
- [x] (19.12) **1.5c:** `report/02_dataset_eda.md`, İngilizce, yaklaşık 300 kelime. Bölüm 19'daki cümleleri birleştirip düzenle.
- [ ] İsteğe bağlı: Fig. 2'deki boş `Age` satırı ve `SurveyScore` sütunu kaldırılarak yer kazanılabilir.

---

## 19. Rapor için hazır İngilizce cümleler

> Bunlar **taslak**. 1.5c'de birleştirip kendi üslubunla düzenle.

**Dataset:**
*The dataset is a modified version of the IBM HR Analytics Employee Attrition dataset, containing 1,499 records and 39 attributes (17 numeric, 9 ordinal, 5 nominal, 3 binary, 4 identifier/constant) with the binary target Attrition.*

**Class imbalance:**
*The target is imbalanced (84.0% No vs. 16.0% Yes, ≈5:1). A trivial classifier predicting "No" for all employees reaches 84% accuracy while detecting none of the leavers; therefore F1-score and recall of the minority class are used as primary metrics.*

**Missing values:**
*Missing values were found in MonthlyIncome and CompensationEstimate (29.8%, always in the same rows), DistanceFromHome (5.1%), WorkLifeBalance (5.0%), and JobRole, where 74 entries were encoded as "<undefined>" (hidden missing values). Chi-square tests showed no significant association between missingness and attrition (all p > 0.05), supporting simple median/mode imputation.*

**Duplicates:**
*29 exact duplicate records were removed before the train/test split to prevent identical samples from appearing in both sets, which would inflate test performance.*

**Outliers:**
*The IQR rule flagged 867 values, most of which reflect naturally right-skewed tenure and salary distributions. Inspecting the sorted values revealed clear discontinuities only in MonthlyIncome (19,973 → 36,371; 10 values) and DistanceFromHome (29 → 75; 14 values). These 24 values were treated as data-entry errors, set to missing and imputed, rather than deleted (which would discard valid information in other attributes) or clipped (which would introduce fabricated values).*

**Derived attributes:**
*Correlation analysis revealed two derived attributes: CareerTenure (r = 0.999 with YearsAtCompany; ≈ 2 × YearsAtCompany, with 30 invalid negative or "-0" entries) and CompensationEstimate (≈ 1.5 × MonthlyIncome; r = 1.00 after excluding the 10 out-of-range incomes, 0.85 with them). Both were removed as redundant. In the 10 out-of-range rows the CompensationEstimate/MonthlyIncome ratio dropped from 1.5 to 0.09–0.68, independently confirming that these MonthlyIncome values are corrupted.*

**Consistency:**
*Logical consistency checks between tenure-related attributes (e.g., YearsAtCompany ≤ TotalWorkingYears) and age revealed no violations.*

**Noise attributes:**
*DepartmentGroup (χ² p = 0.999; attrition 15.9–16.3% across groups) and SurveyScore (Mann-Whitney p = 0.74; r ≈ 0.01 with satisfaction attributes) showed no association with attrition or any other attribute and were removed as noise.*

**Key relationships:**
*Overtime was the strongest categorical predictor (30.5% vs. 10.3% attrition, χ² p < 10⁻²⁰), followed by job role (Sales Representatives 37.0%), marital status (single 25.4%) and business travel frequency (monotonically increasing from 7.8% to 25.2%) (Fig. 1). Leavers were younger (median 32 vs. 36 years), less experienced (7 vs. 10 working years), at lower job levels, earned less (3,102 vs. 5,204) and more often had no stock options (Mann-Whitney p < 10⁻⁹).*

---

## 20. Yapay zekâ kullanım kaydı (AI Usage Statement için)

> Yönerge, hangi aracın hangi aşamada ve hangi amaçla kullanıldığının **şeffaf** biçimde yazılmasını istiyor. Bu bölüm o beyan için ham kayıttır.

| Aşama | Araç | Ne için kullanıldı | Merve'nin yaptığı |
|---|---|---|---|
| Planlama | Gemini, ChatGPT, Claude | Yönergenin özeti, iş planı, görev dağılımı önerisi | Üç öneriyi karşılaştırdı, planı ekip için öneri formatına dönüştürttü |
| Ortam kurulumu | Claude | Adım adım kurulum talimatı, editör ayar dosyaları (`.vscode/settings.json`, `pyrefly.toml`) | Kurulumu yaptı, hataları raporladı |
| EDA kodu | Claude | Her adım için kod şablonları ve açıklamalar. 1.2'deki grafik hatasının teşhisi ve düzeltmesi | Kodu kendi yazdı/uyguladı ve çalıştırdı, çıktıları yorumladı |
| Analiz kararları | Claude (seçenek sunma ve açıklama) | Yöntemlerin anlatımı (MCAR, IQR, ki-kare, Mann-Whitney, Pearson), seçeneklerin artı/eksileri | **Kararları verdi:** sütun türleri, BusinessTravel ordinal (D13), aykırı değerler için NaN yöntemi (D10). **Gizli eksik değeri (`<undefined>`) kendisi buldu** |
| Dokümantasyon | Claude | PROJE_GUNLUGU, YAPILACAKLAR ve bu kayıt dosyasının yazımı | İçeriği yönlendirdi, kontrol etti |
| Rapor metni | Claude | Taslak İngilizce cümleler ve Introduction yapısı önerisi | Son metni kendisi yazacak ve düzenleyecek |
| Introduction (18.12) | Claude, Gemini | Claude: başlık seçenekleri, bölüm yapısı, iki makalenin uygunluk değerlendirmesi, taslaklara geri bildirim, 1. ve 2. paragrafların son düzenlemesi, IEEE kaynak satırları. Gemini: kaynak ekleme önerisi | Başlığı seçti (B), makaleleri buldu, üç paragrafın taslağını yazdı (3. paragraf tamamen kendisinin). Gemini ile Claude'un çelişen önerilerini (okunmamış kaynaklara atıf) karşılaştırıp karar verdi |
| Dataset & EDA (II-A) (18–19.12) | Claude | Bölüm planı ve kelime bütçesi, her kısım için içerik önceliği ve iskelet cümle, taslaklara geri bildirim (olgu, üslup, terim tutarlılığı), Table I'e iki satır eklenmesi (`eda.py`) ve 8 satırlık rapor sürümü, Fig. 1–2 altyazıları, Word yerleşim kontrolü | Metnin tamamını kendisi yazdı ve düzeltti. Table I'e eklenen değerleri EDA sonuçlarıyla doğruladı. Word'de yerleşimi yaptı |

**Örnek beyan cümlesi (son haline ekip karar verecek):**
*"Generative AI tools were used as follows: Gemini and ChatGPT were used to summarize the assignment and draft an initial project plan; Claude was used during the exploratory data analysis to explain statistical methods, provide code templates, help debug plotting code, and suggest draft sentences. All code was executed, verified and interpreted by the group member responsible for each stage, and all analytical decisions (e.g., treatment of outliers, encoding choices) were made by the group."*
