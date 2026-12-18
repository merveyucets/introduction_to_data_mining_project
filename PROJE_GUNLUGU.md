# PROJE GÜNLÜĞÜ – IDM 2026

> **Bu dosya ne?** Projenin ortak hafızası: kim ne yaptı, hangi kararlar hangi gerekçeyle alındı, şu an hangi aşamadayız.
> Çalışmaya başlamadan önce bir göz atman, başkalarının ne yaptığını ve neyi neden öyle yaptığını görmeni sağlar. Böylece aynı işi iki kez yapmayız ve birbirimizin kararlarından haberdar oluruz.
>
> **İlk sürüm hakkında:** Bu dosyanın ilk hali Merve tarafından, Claude (yapay zekâ) yardımıyla hazırlandı. Buradaki kararların hepsi **öneri** niteliğinde. Herkes kendi bölümüyle ilgili önerileri inceleyebilir, kendi analizini yapabilir ve istediğini değiştirebilir. Katılıyorsan aynen devam edebilirsin. Katılmıyorsan aşağıdaki "Ekip Görüşleri" bölümüne ya da Karar Kaydı'na yazman yeterli.

> 📘 **EDA'nın tam ve ayrıntılı kaydı:** [`EDA_CALISMA_KAYDI.md`](EDA_CALISMA_KAYDI.md). Her adımın amacı, yöntemi, bulguları, kararları, sınırları, ekibe aktarılanlar ve rapor cümleleri bu dosyada. Affan, Ertuğrul, Adnan: başlamadan önce özellikle 0, 13 ve 14. bölümleri okuyun.

## Önerilen kullanım
1. **Başlarken:** "Durum Panosu", "Karar Kaydı" ve "Açık Sorular" bölümlerine ve son birkaç günlük kaydına göz atmak.
2. **Bitirirken:** "Günlük" bölümünün en üstüne kısa bir kayıt eklemek (şablon aşağıda) ve Durum Panosu'nda kendi satırını güncellemek.
3. **Başkasının kaydında düzeltme gerekirse:** Eski kaydı silmek yerine yeni bir kayıtla düzeltmek. Böylece geçmiş korunur ve neyin neden değiştiği görünür.
4. **Başkalarını etkileyen bir karar alındığında** (sütun silmek, fonksiyon adını değiştirmek, eşik belirlemek…) Karar Kaydı'na eklemek.
5. **Birinden bir şey beklerken ya da takıldığında** "Açık Sorular" bölümüne yazıp ilgili kişinin adını eklemek (örn. `@Affan`).
6. **Sayısal sonuçları** (skorlar, satır sayıları) "Sonuç Özeti"ne yazmak. Böylece rapordaki sayılar tek bir yerden alınır ve tutarlı olur.

---

## Ekip

| Rol | Görev (yönergedeki ana yapı) | Ad Soyad | Öğrenci No | İletişim |
|---|---|---|---|---|
| Ü1 | Dataset Exploration & EDA | Merve | | |
| Ü2 | Data Preprocessing | Affan | | |
| Ü3 | Classification | Ertuğrul | | |
| Ü4 | Model Evaluation | Adnan | | |
| Temsilci | Birleştirme + teslim | | | |

---

## Durum Panosu  _(son güncelleme: 19.12.2026 – Affan Preprocessing aşamasını bitirdi, sıra Ertuğrul'da)_

### İlerleme

> 🟩 Bitti · 🟨 Devam ediyor / sıradaki · ⬜ Başlamadı · 🟥 Engelli
> Her kare bir alt adımı temsil ediyor (`YAPILACAKLAR.md` dosyasındaki alt başlıklar). Bir aşamayı bitiren, buradaki karesini ve aşağıdaki tabloyu güncellesin.

**GENEL:** 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜ **%46** (35 alt adımın 16'sı bitti)

| Aşama | Sorumlu | İlerleme | | Alt adımlar |
|---|---|---|---|---|
| 0 · Hazırlık | Herkes | 🟩🟩🟩🟩🟩⬜⬜ | 5/7 | klasörler · requirements · config.py · ortam (Merve) · ortam (Affan) · ortam (Ertuğrul) · ortam (Adnan) |
| 1 · EDA | Merve | 🟩🟩🟩🟩🟩 | 5/5 | 1.1 genel tanıma · 1.2 sınıf dağılımı · 1.3 veri kalitesi · 1.4 ilişkiler · 1.5 çıktılar + rapor |
| 2 · Preprocessing | Affan | 🟩🟩🟩🟩🟩🟩 | 6/6 | 2.1 clean · 2.2 split · 2.3 pipeline · 2.4 feature relevance · 2.5 ablation fonk. · 2.6 doğrulama + rapor |
| 3 · Classification | Ertuğrul | ⬜⬜⬜⬜⬜ | 0/5 | 3.1 algoritma seçimi · 3.2 pipeline · 3.3 hiperparametre · 3.4 çıktılar · 3.5 rapor |
| 4 · Evaluation | Adnan | ⬜⬜⬜⬜⬜ | 0/5 | 4.1 hazırlık · 4.2 metrikler · 4.3 grafikler · 4.4 ileri analiz · 4.5 rapor |
| 5 · Rapor birleştirme | Herkes | ⬜⬜⬜⬜ | 0/4 | şablon + bölümler · figür/tablo · 4 sayfa kontrolü · katkı + AI beyanı + son okuma |
| 6 · Teslim | Temsilci | ⬜⬜⬜ | 0/3 | main.py testi · zip · yükleme |

### İş tablosu

| İş | Sorumlu | Durum | Önerilen hedef | Not |
|---|---|---|---|---|
| Ortam kurulumu | Herkes | 🟨 Merve 🟩, Affan 🟩, diğerleri ⬜ | 16 Ara | Merve: Python 3.14.4, pandas 3.1.2, scikit-learn 1.10.0. Aynı sürümler kurulursa sonuçlar birebir aynı çıkar |
| `config.py` + klasör yapısı | Merve | 🟩 Bitti | 16 Ara | `code/config.py`, `code/requirements.txt`, `outputs/`, `report/` oluşturuldu |
| EDA + veri kalitesi | Merve | 🟩 Bitti (19.12): 1.1–1.5, Introduction + Dataset & EDA taslakları `report/` içinde |  17 Ara öğle | Sütun türleri `code/eda.py` → `COLS_*` listelerinde (Affan için) |
| `clean()` + `split()` | Affan | 🟩 Bitti (19.12) | 17 Ara öğle | Ertuğrul ve Adnan bunu kullanacak. Kullanım örneği `code/preprocessing.py` başında |
| `build_preprocessor()` + feature relevance | Affan | 🟩 Bitti (19.12) | 17 Ara akşam | II-B taslağı ve kaynakça `report/` içinde |
| Modeller + CV + GridSearch | Ertuğrul | ⬜ | 18 Ara öğle | |
| Değerlendirme fonksiyonları | Adnan | ⬜ | 17 Ara | geçici modelle |
| Test değerlendirmesi + ablation + threshold | Adnan | ⬜ | 18 Ara akşam | |
| Rapor bölüm taslakları | Herkes | ⬜ | 19 Ara öğle | |
| IEEE birleştirme + 4 sayfa kontrolü | Temsilci | ⬜ | 19 Ara akşam | |
| Son okuma + kod testi + yükleme | Temsilci | ⬜ | 20 Ara akşam | |

---

## Karar Kaydı

> Aşağıdaki kararların hepsi şu an **öneri**. Merve ve Claude'un ilk analizine dayanıyorlar. Her biri ekipçe gözden geçirilsin diye gerekçesiyle yazıldı. Bir karara katılıyorsan "Ekip görüşü" sütununa adını yazabilirsin. Değiştirmek istiyorsan yeni bir satır ekleyip (örn. D3b) neden değiştirdiğini yazabilirsin.
> Numaralar, kodda ve raporda atıf yapmayı kolaylaştırmak için verildi (örn. kod yorumunda `# D4`).
>
> Durum simgeleri: 💡 Öneri · 🔍 Veriyle doğrulanacak · 👍 Ekipçe kabul edildi · 🔁 Değiştirildi

| # | Tarih | Öneri | Gerekçe | Öneren | Durum | Ekip görüşü |
|---|---|---|---|---|---|---|
| D1 | 16.12 | Dil: **Python** (pandas, scikit-learn, imbalanced-learn) | Yönerge Python/MATLAB'a izin veriyor, sklearn Pipeline ile leakage kontrolü kolay | Merve + Claude | 💡 Öneri | |
| D2 | 16.12 | Hedef: `Attrition` (Yes=1, No=0), ikili sınıflandırma | Veri setinin doğal hedefi | Merve + Claude | 💡 Öneri | |
| D3 | 16.12 | Algoritmalar: DT, RF, Naive Bayes, KNN (+ ops. LR) | Hepsi derste işlendi, farklı aileleri temsil ediyor (ağaç, ensemble, olasılıksal, mesafe) | Merve + Claude | 💡 Öneri | |
| D4 | 16.12 | Kopya satırlar split'ten **önce** silinir | Train/test sızıntısını önlemek | Merve + Claude | 💡 Öneri | |
| D5 | 16.12 | Imputation, scaling, encoding ve SMOTE sadece train'e fit edilir, hepsi Pipeline içinde | Leakage önleme | Merve + Claude | 💡 Öneri | |
| D6 | 16.12 | Ana metrik **F1 (Yes sınıfı)**, ek olarak Recall, PR-AUC, ROC-AUC. Accuracy tek başına kullanılmaz | Sınıf dengesizliği (%16 Yes). EDA 1.2 kanıtı: herkese "No" diyen model accuracy = 0.840 alıyor ama hiçbir ayrılanı bulamıyor | Merve + Claude | 💡 Öneri | |
| D7 | 16.12 | Split 80/20 stratified, `random_state=42`, 5-fold stratified CV | Tekrarlanabilirlik, dengeli sınıf oranı | Merve + Claude | 💡 Öneri | |
| D8 | 16.12 | Silinecek sütunlar: EmployeeCount, Over18, StandardHours (sabit), EmployeeNumber (kimlik), **CompensationEstimate**, **CareerTenure** (türetilmiş) | Sabitler: n_unique=1 (1.1). CareerTenure: r(YearsAtCompany)=0.999, ≈2×YAC±2, 30 geçersiz değer (1.3d). CompensationEstimate: aykırılar hariç r(MonthlyIncome)=1.000, ≈1.5×MI, aynı 447 satırda eksik (1.3a, 1.4a). Tutulursa aynı bilgi iki kez girer (multicollinearity, özellikle NB'yi bozar) | Merve (EDA ile doğrulandı) | ✅ Veriyle doğrulandı (Affan uygulayacak) | Merve 👍 |
| D9 | 16.12 | Gürültü sütunları **DepartmentGroup** ve **SurveyScore** silinsin | DepartmentGroup: A–D'de ayrılma %15.9–16.3, ki-kare p=0.999 (1.4b). SurveyScore: Mann-Whitney p=0.74, medyan 54'e karşı 51, memnuniyet değişkenleriyle r≈0.01 (1.4a/c). İkisinin de anlamı belirsiz, sonradan eklenmiş. **Not:** p>0.05 çıkan gerçek değişkenler (HourlyRate, MonthlyRate, PercentSalaryHike, Education vb.) otomatik silinmez, Affan'ın MI analizine bırakılır | Merve (EDA 1.4b–c) | ✅ Veriyle doğrulandı (Affan uygulayacak) | Merve 👍 |
| D10 | 16.12 | Aralık dışı: MonthlyIncome > 19999 (10 değer) ve DistanceFromHome > 29 (14 değer) → **NaN yapılıp eksik değer gibi doldurulur** | Sıralı değerlerde kopuk sıçrama var: MonthlyIncome 19.973 → 36.371, DistanceFromHome 29 → 75. Arada hiç değer yok, yani veri hatası. Silmek diğer sütunlardaki doğru bilgiyi kaybettirir, sınıra çekmek (clip) uydurma değer üretir. NaN + train'den öğrenilen doldurma en tarafsız yöntem | Merve (EDA 1.3c ile doğrulandı) | 💡 Öneri (Affan uygulayacak) | Merve 👍 |
| D11 | 16.12 | Arşiv adı: `Ad_Soyad_EmployeeAttrition.zip` | Yönergedeki iki kuralı da karşılıyor | Merve + Claude | 💡 Öneri (hocaya sorulabilir) | |
| D12 | 16.12 | Sütun türleri `code/eda.py` içindeki `COLS_*` listelerine göre (tablo: Günlük → 16.12 Merve EDA 1.1) | Encoding türünü belirliyor: ikili → tek 0/1 sütun, nominal → one-hot, ordinal → sıra korunur | Merve | 💡 Öneri | |
| D13 | 16.12 | `BusinessTravel` **ordinal**: Non-Travel=0 < Travel_Rarely=1 < Travel_Frequently=2 | Seyahat sıklığında doğal bir sıra var; one-hot ile bu bilgi kaybolurdu. Metin olduğu için eşleme elle yapılmalı | Merve | 💡 Öneri (Affan uygulayacak) | |
| D14 | 16.12 | `PerformanceRating` **ikili** (yalnızca 3 ve 4 değerleri var) | 2 değerli sütun tek 0/1 sütunla temsil edilir | Merve | 💡 Öneri | |
| D15 | 16.12 | `JobRole` içindeki `"<undefined>"` değeri **eksik değer** sayılır: `read_csv(..., na_values=["<undefined>"])` | 74 satırda geçen gizli eksik değer, `isna()` ile yakalanmıyor. Doldurma yöntemi Affan'ın kararı: "Unknown" kategorisi / bölüm içi mod / Department+JobLevel'e göre | Merve | 💡 Öneri (Affan karar verecek) | |
| D16 | 19.12 | Eksik `MonthlyIncome`: kişinin **JobLevel grubunun medyanı** | Bilinen maaşlar gizlenip tahmin edildi: ortalama hata 3345 → 887. Tek medyan, 5. seviyedeki birine de 4.946 yazardı | Affan | ✅ Uygulandı | |
| D17 | 19.12 | Eksik `JobRole`: ayrı bir **"Unknown"** kategorisi (D15'in cevabı) | En iyi tahmin bile yalnızca %62 doğru. Department ve JobLevel zaten modelde, bilgi kaybı yok | Affan | ✅ Uygulandı | |
| D18 | 19.12 | `DistanceFromHome` → medyan (7), `WorkLifeBalance` → en sık değer (3) | Başka bir sütun bunları anlamlı biçimde tahmin etmiyor | Affan | ✅ Uygulandı | |
| D19 | 19.12 | Zayıf 10 özellik **silinmez**, 30 özelliğin hepsi kalır | 5 modelde silmenin CV F1 etkisi en fazla ±0.03 ve yönü tutarsız | Affan | ✅ Uygulandı (Ertuğrul isterse kendi modelinde deneyebilir) | |
| D20 | 19.12 | `clean_minimal()` **kopyaları siler** (plandaki "hiçbir satırı silme"den farklı) ve `build_basic_preprocessor()` ile kullanılır | Kopyalar kalsaydı testteki 300 kişinin 11'i eğitimde de olurdu ve iki test seti farklı kişilerden oluşurdu | Affan | ✅ Uygulandı (Adnan kullanacak) | |

## Ekip Görüşleri

> Önerilere genel olarak katılıyor musun? Eklemek ya da değiştirmek istediğin bir şey var mı? Buraya kısaca yazabilirsin.

| Kişi | Görüş / öneri | Tarih |
|---|---|---|
| Merve | Planı Claude ile birlikte hazırladım. Herkesin görüşüne açık. | 16.12 |
| Affan | | |
| Ertuğrul | | |
| Adnan | | |

---

## Açık Sorular / Engeller

| # | Soru / Engel | Kimden bekleniyor | Durum |
|---|---|---|---|
| Q1 | Rol dağılımı ✔ (Ü1 Merve, Ü2 Affan, Ü3 Ertuğrul, Ü4 Adnan). Temsilci kim? Soyadları ve öğrenci numaraları? | Grup | Kısmen çözüldü |
| Q2 | Ortak klasör ✔ **GitHub:** https://github.com/merveyucets/introduction_to_data_mining_project (public). Kurulum ve git kullanımı README'de | Merve | ✅ Çözüldü (17.12) |
| Q3 | Arşiv adı için hocaya e-posta atılacak mı? | Temsilci | Açık |
| Q4 | Kod formatı: `.py` (önerilen) mi, notebook mu? | Grup | Açık |
| Q5 | EDA 1.4a–c hızlı geçildi. Merve soruları (korelasyon, kategorik/sayısal testler) 18.12'de detaylı inceleyip cevaplayacak. Sonuçlar günlükte hazır, kararlar (D8, D9) değişmez | Merve | Açık (18.12) |

---

## Sonuç Özeti  _(sayılar geldikçe doldurulacak)_

### Veri
| Ölçü | Değer | Kaynak |
|---|---|---|
| Ham satır / sütun | 1499 / 39 | ön inceleme |
| Sınıf dağılımı (ham veri) | No 1259 (%84.0) / Yes 240 (%16.0), yaklaşık 5,2:1 | Merve, EDA 1.2 ✔ |
| Çoğunluk sınıfı baseline accuracy | 0.840 | Merve, EDA 1.2 ✔ |
| Kopya satır | 29 (26 No, 3 Yes). EmployeeNumber tekrarlarıyla birebir aynı | Merve, EDA 1.3b ✔ |
| Gizli eksik: JobRole `<undefined>` | 74 (%4.9), ayrılma oranı 0.203. Dağılım: R&D 51, Sales 19, HR 4 | Merve, EDA 1.3a ✔ |
| MonthlyIncome & CompensationEstimate | 447 satırın **tamamı** aynı satırlarda eksik, yani türetilmiş sütun şüphesi | Merve, EDA 1.3a ✔ |
| Eksik satırlarda ayrılma oranı (genel 0.160) | MonthlyIncome 0.148 · DistanceFromHome 0.224 · WorkLifeBalance 0.173 · JobRole 0.203 | Merve, EDA 1.3a ✔ |
| Sayısal × Attrition (Mann-Whitney, medyan Yes/No) | TotalWorkingYears 7/10 p=1.9e-13 · JobLevel 1/2 p=8.1e-13 · YearsAtCompany 3/5 p=2.4e-12 · StockOptionLevel 0/1 p=3.4e-11 · MonthlyIncome 3102/5204 p=4.8e-11 · Age 32/36 p=2.5e-10 · YearsInCurrentRole, YearsWithCurrManager 2/3 · JobInvolvement, JobSatisfaction, EnvironmentSatisfaction p<0.001 · DistanceFromHome 9/7 p=0.002 · **anlamsız:** SurveyScore p=0.74, HourlyRate 0.78, MonthlyRate 0.57, PercentSalaryHike 0.29, NumCompaniesWorked 0.26, Education 0.20, RelationshipSatisfaction 0.11 | Merve, EDA 1.4c ✔ (`t_eda_numeric_mannwhitney.csv`) |
| Kategorik × Attrition (ki-kare) | OverTime p=1.9e-21 (Yes %30.5 / No %10.3) · JobRole p=7.5e-14 (Sales Rep %37.0 … Research Director %2.5) · MaritalStatus p=7.1e-11 (Single %25.4 / Married %12.5 / Divorced %9.9) · BusinessTravel p=1.8e-06 (Freq %25.2 / Rarely %14.8 / Non %7.8) · EducationField p=0.003 · Department p=0.003 (Sales %20.7 / HR %18.2 / R&D %13.7) · **anlamsız:** Gender p=0.236, PerformanceRating p=1.000, DepartmentGroup p=0.999 | Merve, EDA 1.4b ✔ (`t_eda_categorical_chi2.csv`) |
| Korelasyon (en yüksek çiftler) | YearsAtCompany–CareerTenure 0.999 · JobLevel–CompensationEstimate 0.954 · MonthlyIncome–CompensationEstimate 0.849 (aykırılar hariç **1.000**) · MonthlyIncome–JobLevel 0.813 · TotalWorkingYears–JobLevel 0.781 · YearsAtCompany–YearsWithCurrManager 0.773 (doğal) | Merve, EDA 1.4a ✔ |
| CompensationEstimate / MonthlyIncome oranı | Normal satırlar ≈1.50 (1.26–1.75). 10 aykırı satırda 0.09–0.68, yani MonthlyIncome'un bozulduğunun ikinci kanıtı | Merve, EDA 1.4a ✔ |
| CareerTenure geçersiz değerler | 16 negatif (-1) + 14 "-0" = 30. Hepsi YearsAtCompany=0 olan satırlarda. CareerTenure ≈ 2×YearsAtCompany + sapma(−2…+2): 873 satırda fark 0, 607 satırda ±1 | Merve, EDA 1.3d ✔ |
| Mantıksal tutarlılık kontrolleri | 5 kontrol, **0 ihlal** (YAC ≤ TWY, YICR/YWCM/YSLP ≤ YAC, Age−TWY ≥ 14) | Merve, EDA 1.3d ✔ |
| Aykırı değerler (IQR vs gerçek hata) | IQR toplam 867 değer işaretledi. Gerçek hata 24: MonthlyIncome 10 (> 19.999, 36.371–41.007), DistanceFromHome 14 (> 29, 75–86). Diğerleri doğal (sağa çarpık kıdem/maaş, dar IQR'lı TrainingTimesLastYear) | Merve, EDA 1.3c ✔ |
| Ki-kare (eksiklik × Attrition) p-değerleri | MonthlyIncome 0.435 · DistanceFromHome 0.164 · WorkLifeBalance 0.874 · JobRole 0.389. Hepsi > 0.05, yani eksiklik hedefle ilişkisiz | Merve, EDA 1.3a ✔ |
| Temizlik sonrası satır / sütun | 1470 / 31 (30 özellik + hedef). Pipeline sonrası 48 sütun | Affan ✔ (`preprocessing.py`) |
| Train / Test boyutu | 1176 / 294 | Affan ✔ |
| Yes oranı (train / test) | %16.2 (190) / %16.0 (47) | Affan ✔ |
| Maaş doldurma hatası (train, MAE) | Genel medyan 3345 · JobLevel medyanı **887** | Affan ✔ (`t_imputation_check.csv`) |
| JobRole tahmin doğruluğu (train) | En sık rol 0.230 · Department + JobLevel 0.618 | Affan ✔ (`t_imputation_check.csv`) |
| En yüksek MI (train) | MonthlyIncome 0.033 · OverTime 0.029 · JobRole 0.027 · JobLevel 0.024 | Affan ✔ (`t_feature_relevance.csv`) |
| Eksik: MonthlyIncome / CompensationEstimate / DistanceFromHome / WorkLifeBalance | 447 / 447 / 76 / 75 | Merve, EDA 1.1 ✔ |
| Sabit sütunlar | EmployeeCount, Over18, StandardHours | Merve, EDA 1.1 ✔ |
| Sütun türleri (kimlik-sabit / ikili / nominal / ordinal / sayısal / hedef) | 4 / 3 / 5 / 9 / 17 / 1 = 39 | Merve, EDA 1.1 ✔ |

### Modeller (CV – Ü3)
| Model | Dengeleme | En iyi parametreler | CV F1 | CV Recall | CV ROC-AUC |
|---|---|---|---|---|---|
| | | | | | |

### Test (Ü4)
| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|---|
| Dummy (majority) | | | | | | |
| | | | | | | |

---

## Geçici Veri Hazırlama (isteğe bağlı: Affan'ın kodu hazır olana kadar Ertuğrul ve Adnan kullanabilir)

> ⚠️ **19.12: Artık gerek yok.** `code/preprocessing.py` hazır, aşağıdaki kodu kullanmayın.

```python
# GEÇİCİ – Ü2'nin preprocessing.py'si hazır olunca silinecek
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("Project_IDM_2026/IBM_HR_Attrition_Modified.csv", na_values=["NaN"])
df = df.drop_duplicates()
df = df.drop(columns=["EmployeeCount", "Over18", "StandardHours", "EmployeeNumber",
                      "CompensationEstimate", "CareerTenure"])
y = (df.pop("Attrition") == "Yes").astype(int)
X = pd.get_dummies(df, drop_first=True)
X = X.fillna(X.median(numeric_only=True))   # GEÇİCİ: leakage var, sadece kod denemek için!
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
```

---

## Günlük  _(en yeni kayıt en üstte)_

### Kayıt şablonu (kopyalayıp doldurun)
```
### [GG.AA.YYYY SS:DD] – <Ad> (<Rol>)
**Ne yaptım:**
- ...
**Bulgular / sayılar:**
- ...
**Aldığım kararlar:** (Karar Kaydı'na da eklendi mi? D#)
- ...
**Değişen/oluşan dosyalar:**
- ...
**Sonraki adım / başkalarından beklediğim:**
- ...
```

---

### [19.12.2026] – Affan (Ü2) – Data Preprocessing ✅ (2.1–2.6 bitti)
**Ne yaptım:**
- `code/preprocessing.py`: `load_raw`, `clean`, `split`, `build_preprocessor`, `clean_minimal`, `build_basic_preprocessor`.
- `code/feature_relevance.py`: MI + şans sınırı + 10 zayıf özelliği silme denemesi.
- `code/imputation_check.py`: maaş ve iş rolü doldurma yöntemlerinin karşılaştırması.
- `report/03_preprocessing.md` (II-B) ve `report/07_references.md`.

**Bulgular / sayılar:**
- 1499 × 39 → 1470 × 31. Train 1176 (190 Yes), test 294 (47 Yes). Pipeline sonrası 48 sütun, 0 eksik.
- 10 şüpheli maaşın 9'u JobLevel 1–3'te, 5. seviyeden kimse yok. Örnek: 1. seviyede 22 yaşında biri 36.920 görünüyor, o seviyedeki diğer en yüksek maaş 4.963. Yani bunlar üst yönetici maaşı değil.
- SurveyScore MI sıralamasında 8. ama şans sınırının altında (0.015 < 0.018). Silme kararı (D9) train verisiyle de doğrulandı.

**Aldığım kararlar:** D16–D20. D4, D8, D9, D10, D13–D15 aynen uygulandı.

**Plandan sapma:** `t2_preprocessing_steps.csv` üretilmedi, Table I ile aynı bilgiyi tekrar ediyordu.

**Ertuğrul için:**
```python
from preprocessing import load_raw, clean, split, build_preprocessor
X_train, X_test, y_train, y_test = split(clean(load_raw()))
prep = build_preprocessor(scale=True)   # KNN, LR: True · DT, RF: False
```
- `prep` önceden fit edilmez, `imblearn` Pipeline'ının ilk adımı olur: prep → (SMOTE) → model. Böylece her CV fold'unda yeniden öğrenilir. II-B metni bunu söylüyor.
- `X_test` model seçiminde kullanılmaz.

**Adnan için:**
- Ablation'ın "ön işleme yok" satırı: `split(clean_minimal(load_raw()))` + `build_basic_preprocessor()`. Test kişileri `clean()` ile birebir aynı.
- Train üzerindeki ön denemede ham/temiz farkı küçük çıktı (F1 farkı −0.01 ile +0.02 arası). Testte de küçük çıkarsa şaşırmayın, olduğu gibi yazalım.
- Veri **kurgusal** (Kaggle açıklamasından doğrulandı), sınırlılık olarak yazılabilir.

**Merve için (öneri, dosyalarına dokunmadım):**
- II-A'daki "supporting simple imputation" ifadesi maaş için artık tam uymuyor (D16). Örneğin: "supporting imputation from the observed values (Sec. II-B)".
- Aralık dışı uzaklıklar için ikinci bir kanıtımız yok, "likely errors" demek daha doğru olur. Maaş için yukarıdaki JobLevel karşılaştırması ek kanıt olabilir.
- [2] künyesi doğrulandı: yazar "Pavansubhash", yıl 2017. Düzeltilmiş hali `report/07_references.md` içinde.

**AI kullanımı:** Bu aşamada yapay zekâdan (Claude) yararlanıldı, ayrıntısı rapordaki AI beyanında yazılacak. Aykırı maaşların gerçek olup olmadığını ve sütun silme gerekçelerini Affan sorguladı, ek kontroller bunun üzerine yapıldı. D16–D20 kararlarını Affan verdi.

---

### [19.12.2026] – Merve (Ü1) – 1.5c Dataset & EDA (II-A) taslağı ✅ → EDA aşaması bitti
**Ne yaptım:**
- `report/02_dataset_eda.md`: 326 kelime (bütçe 250–300, birleştirmede gerekirse kısaltılacak). Yapı: giriş (veri kimliği + leakage notu) → *1) Class distribution* → *2) Data quality* → *3) Relationships with attrition*.
- Figür/tablo yerleşimi ve altyazılar hazır: **Fig. 1** (1. kısımdan sonra; (a) 1. kısımda, (b)–(d) 3. kısımda atıflı), **Table I** + **Fig. 2** (2. kısımdan sonra). Word'de ilk deneme yapıldı.
- **Table I rapor sürümü 8 satır** (14 satırlık CSV'den birleştirilerek: constant+identifier, 4 missing → 1, 2 out-of-range → 1, CareerTenure geçersiz değerleri "Derived" satırına). Word'e yapıştırılacak metin bu konuşmada üretildi.

**İlke:** Metin gerekçeyi, tablo ve figür sayıları taşır. Table I ve Fig. 1'deki sayılar metinde tekrar edilmedi.

**Word'de dikkat (birleştirecek kişi için):**
- Şablondaki **kırmızı uyarı metni** ("IEEE conference templates contain guidance text…") teslimden önce silinmeli.
- Tablo hücreleri sola hizalı, 8 pt, yalnızca yatay çizgiler. Başlık ve altyazılar için şablon stilleri ("table head", "figure caption") kullanılsın, elle italik verilmesin.
- Metinde LaTeX (`$\chi^2$`) kalmasın: χ², 10⁻⁹ gibi doğrudan karakterler kullanılsın.

**Ekibe:**
- **Affan:** II-A "simple imputation" ve "(Sec. II-B)" diyor, yani doldurma yönteminin ayrıntısı senin bölümünde. Giriş paragrafındaki "data-driven preprocessing steps (imputation, scaling, and balancing) were fitted exclusively on the training set" cümlesini II-B'de tekrar edersen birini kısaltalım. BusinessTravel'daki düzenli artış (%8 → %15 → %25, Fig. 1d) ordinal kodlama kararını (D13) destekliyor, II-B'de Fig. 1d'ye atıf yapabilirsin.
- **Adnan:** Ana metrikler II-A'da "F1-score and recall of the minority class, alongside PR-AUC" olarak yazıldı (D6). III-A'daki metrik listesi bununla uyumlu olsun.

**Açık kalanlar (Ü1):** Table I kodunun 8 satırlık sürüme güncellenmesi (karar bekliyor) · 1.4b `set_xlim(0, 40)` · Q5.

**AI kullanımı:** Claude yapı, içerik ve dil geri bildirimi verdi, Table I'in 8 satırlık rapor sürümünü ve Fig. 1–2 altyazılarını yazdı. Metnin tamamını Merve yazdı ve geri bildirimlere göre düzeltti.

---

### [18.12.2026] – Merve (Ü1) – Table I düzeltmesi
- `eda.py` → `step3d_logic_and_summary()`: Table I'e iki satır eklendi: **Derived (redundant)** (CareerTenure, CompensationEstimate) ve **Noise (uninformative)** (DepartmentGroup, SurveyScore). Action sütununda iç adım numarasına atıf yapan "See Sec. 1.4" hücreleri "Attribute dropped (derived)" olarak düzeltildi. Tablo 12 satırdan 14 satıra çıktı, sayılar değişmedi.
- Neden: II-A'daki Data quality kısmı Table I'e atıf yapacak. Introduction'da vaat edilen "redundant or uninformative attributes" bulgusu tabloda yoktu.
- Not: Tablo IEEE sütununda yaklaşık çeyrek sayfa kaplayabilir. Yer gerekirse 4 "Missing values" satırı birleştirilebilir (II-A yazılınca karar verilecek).
- **Affan:** Action sütunu D8–D10 kararlarını yansıtıyor. Preprocessing'de farklı bir şey yaparsan bu sütunu birlikte güncelleyelim.

---

### [18.12.2026] – Merve (Ü1) – 1.5b Introduction taslağı ✅
**Ne yaptım:**
- `report/01_introduction.md`: 3 paragraf, 205 kelime (bütçe 180–220). Yapı: bağlam (ayrılmanın maliyeti) → problem (ikili sınıflandırma, iki zorluk: %16 dengesizlik + veri kalitesi) → amaç ve 3 katkı.
- Literatür: `makale/` klasörüne iki makale eklendi. **Pöppel ve ark. (2026, Decision Support Systems)** uygun bulundu (maliyet 1,5–5 kat maaş; IBM/Kaggle verisinin alanda yaygınlığı; DT/RF/LR ve F1 kullanımı). Khassawneh (2026, otelcilik, SEM anketi) konuyla ilgisiz bulundu, kullanılmadı.

**Aldığım kararlar:**
- **Rapor başlığı (öneri):** *Predicting Employee Attrition under Class Imbalance: A Comparison of Classification Algorithms*. Model isimleri bilerek yazılmadı: model listesi değişirse başlık değişmesin.
- **Bölüm yapısı (öneri):** I. Introduction · II. Dataset and Methodology (A. Dataset and EDA — *1) Class distribution, 2) Data quality, 3) Relationships with attrition*; B. Data Preprocessing; C. Classification Methods) · III. Experimental Results (A. Setup, B. Model Comparison, C. Effect of Preprocessing and Class Balancing) · IV. Discussion and Conclusion · References · Contributions of Group Members and AI Usage Statement (yönerge gereği **en sonda**). III ve IV alt başlıkları Adnan'ın, II-C Ertuğrul'un onayına açık.
- **Atıf ilkesi:** Yalnızca okunan kaynağa atıf. "1,5–5 kat" rakamı Pöppel'e atıflandı; Pöppel'in kendi kaynaklarına ([6] Ekawati, [7] Sesil) okunmadığı için atıf yapılmadı (Gemini aksini önermişti, gerekçesi zayıf bulundu).
- "Voluntary" kelimesi yalnızca kaynağın maliyet iddiası için kullanıldı: IBM verisi ayrılmanın gönüllü olup olmadığını belirtmiyor.

**Ekibe:**
- **Affan (References):** [1] ve [2]'nin IEEE satırları `report/01_introduction.md` sonunda. [2]'nin yazar/yıl bilgisi Kaggle sayfasından doğrulanacak.
- **Ertuğrul / Adnan:** Introduction (ii) leakage-free karşılaştırma ve (iii) ablation vaat ediyor. Yapılamazsa birleştirmede bu maddeler çıkarılmalı. Pöppel [29] (Talebi ve ark. 2025, sistematik derleme) algoritma gerekçesi için kaynak olabilir.
- **Adnan (Discussion):** Kaggle sayfası verinin IBM tarafından üretilmiş **kurgusal** veri olduğunu söylüyor olabilir (doğrulanacak). Pöppel'in "sentetik veri genellenebilirliği sınırlar" uyarısıyla birlikte sınırlılık olarak yazılabilir.

**AI kullanımı:** Claude yapı, içerik ve dil geri bildirimi verdi. 1. ve 2. paragrafların son hali Merve'nin taslakları üzerinden Claude tarafından düzenlendi, 3. paragraf Merve'nin. [2] kaynak satırı Claude'un hafızasından yazıldı, doğrulanacak.

**Sonraki adım:** 1.5c – Dataset & EDA (II-A), `report/02_dataset_eda.md`, 250–300 kelime. Önce Table I'deki "See Sec. 1.4" hücreleri düzeltilecek (✔ yapıldı, üstteki kayda bakınız).

---

### [17.12.2026 gece] – Merve (Ü1) – GitHub reposu açıldı
- Proje https://github.com/merveyucets/introduction_to_data_mining_project adresine yüklendi (`main` dalı). Kod, md dosyaları, outputs, veri seti, yönerge ve ders notları dahil.
- Eklenenler: `README.md` (ekip için kurulum, okuma sırası, git kullanımı) ve `.gitignore` (`__pycache__`, `*.joblib`, Word kilit dosyaları).
- **Affan, Ertuğrul, Adnan:** `git clone` → `pip install -r code/requirements.txt` → README'deki okuma sırası. Göndermeden önce mutlaka `git pull`.
- Repo **public**. Teslime kadar başka grupların görebileceği bilinerek bu tercih yapıldı.

---

### [17.12.2026 gün sonu] – Merve (Ü1) – Günün özeti 📘
**Bugün (16–17.12) tamamlananlar:** Ortam kurulumu → EDA 1.1 → 1.2 → 1.3a–d → 1.4a–c → 1.5a. EDA'nın 5 adımından 4'ü bitti, 1.5'in ilk parçası da tamamlandı.

**Tam kayıt:** [`EDA_CALISMA_KAYDI.md`](EDA_CALISMA_KAYDI.md) (20 bölüm). İçinde: her adımın amacı, neden o yöntemin seçildiği, bulgular, bulgunun bize ne verdiği ve ne vermediği, verilen kararlar, adımlar arası akıl yürütme zinciri, EDA'nın sınırları, öğrenilen dersler, Affan/Ertuğrul/Adnan'a aktarılanlar, rapor için hazır İngilizce cümleler ve AI kullanım kaydı.

**Düzeltme:** Daha önce "IQR 852 değer işaretledi" yazılmıştı. Doğrusu **867** (tablo toplamı). Günlükte ve YAPILACAKLAR'da düzeltildi.

**18.12 için açık kalanlar:**
- 1.4a–c sorularını detaylı inceleyip cevaplamak (Q5).
- 1.4b grafiğine `ax.set_xlim(0, 40)` eklemek.
- 1.5b Introduction taslağı (`report/01_introduction.md`).
- 1.5c Dataset & EDA taslağı (`report/02_dataset_eda.md`).

**Ekibe:** Affan'ın `clean()` fonksiyonu için gereken tüm kararlar hazır (kayıt dosyası, Bölüm 14).

---

### [17.12.2026] – Merve (Ü1) – EDA 1.5a Rapor figürleri ✅
**Ne yaptım:**
- `step5_report_figures()`: IEEE tek sütun genişliğinde (3,5 inç) iki rapor figürü oluşturdum.
  - **Fig. 1** `outputs/figures/fig1_eda_overview.png`: (a) sınıf dağılımı 1259/240, (b) OverTime %10'a karşı %30, (c) MaritalStatus %10/%13/%25, (d) BusinessTravel %8/%15/%25. Kesikli çizgi genel oran (%16), üç panel aynı ölçekte (0–40).
  - **Fig. 2** `outputs/figures/fig2_corr_compact.png`: 10 sütunluk korelasyon ısı haritası, değerler kutularda yazılı. CareerTenure–YearsAtCompany 1.00, CompensationEstimate–JobLevel 0.95, CompensationEstimate–MonthlyIncome 0.85, SurveyScore ≈ 0 (gürültü).
- Adlandırma: `fig*` = rapora girecek figürler, `f*` = keşif grafikleri (rapora girmez).

**EDA'nın rapordaki parçaları:** Table I (`t1_data_quality.csv`) + Fig. 1 + Fig. 2.
**Temsilci / rapor birleştiren için:** Bu iki PNG tek sütun genişliğinde (3,5 inç), Word'de küçültmeden ekleyin.

**Sonraki adım:** 1.5b – Introduction taslağı (`report/01_introduction.md`).

---

### [17.12.2026] – Merve (Ü1) – EDA 1.4c Sayısal değişkenler ✅ (1.4 tamamlandı)
**Ne yaptım:**
- `step4c_numeric()`: 25 sayısal + ordinal sütunda Yes/No medyanları ve Mann-Whitney U testi → `outputs/tables/t_eda_numeric_mannwhitney.csv`. 6 panelli boxplot → `outputs/figures/f4_numeric_by_class.png`. D10'daki hatalı 24 değer analiz kopyasında NaN yapıldı.
- Neden Mann-Whitney? Maaş ve kıdem sağa çarpık, ordinal sütunlar 1–4 puan. t-testinin normallik varsayımı sağlanmıyor.

**Bulgular:**
- **Ayrılan profili:** daha genç (32'ye karşı 36), daha az deneyimli (TotalWorkingYears 7'ye karşı 10), şirkette daha yeni (3'e karşı 5 yıl), giriş seviyesinde (JobLevel 1'e karşı 2), düşük maaşlı (3.102'ye karşı 5.204), hisse opsiyonu yok (0'a karşı 1). Memnuniyet puanları (iş, ortam, katılım) da anlamlı ölçüde düşük.
- **SurveyScore = gürültü** (p=0.74). D9 tamamen doğrulandı.
- p>0.05 çıkan gerçek değişkenler (HourlyRate, MonthlyRate, PercentSalaryHike, NumCompaniesWorked, Education, RelationshipSatisfaction) **otomatik silinmemeli**. Anlamları var, başka değişkenlerle birlikte işe yarayabilirler.
- **Grafik notu:** Boxplot, az değerli ordinal sütunlarda (StockOptionLevel) farkı göstermiyor. Rapor için seviye bazında ayrılma oranı grafiği daha uygun.

**1.4b + 1.4c birleşik yorum (Discussion için):**
> *Attrition concentrates among young, early-career, entry-level employees with low pay and no stock options, especially when combined with high workload (overtime, frequent travel). Sales Representatives (37%) exemplify this profile.*

**Affan için:** DepartmentGroup + SurveyScore silinsin (D9 ✅). Diğer p>0.05 sütunlar için MI analizi senin kararın.

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/figures/f4_numeric_by_class.png`, `outputs/tables/t_eda_numeric_mannwhitney.csv`

**Bekleyen küçük düzeltme:** 1.4b grafiğine `ax.set_xlim(0, 40)` eklenecek.

**Sonraki adım:** 1.5 – rapor figürlerinin seçimi + Introduction ve Dataset & EDA taslakları.

---

### [17.12.2026] – Merve (Ü1) – EDA 1.4b Kategorik değişkenler ✅
**Ne yaptım:**
- `step4b_categorical()`: 9 kategorik değişken için kategori bazında ayrılma oranı ve ki-kare testi → `outputs/tables/t_eda_categorical_chi2.csv`. 6 panelli grafik → `outputs/figures/f3_attrition_by_cat.png`.

**Bulgular:**
- **En güçlü sinyaller:** OverTime (Yes %30.5'e karşı No %10.3, yaklaşık 3 kat), JobRole (Sales Representative %37.0, Research Director %2.5), MaritalStatus (Single %25.4, Divorced %9.9), BusinessTravel (Frequently %25.2, Non-Travel %7.8).
- BusinessTravel'da Non < Rarely < Frequently şeklinde düzenli bir artış var. Bu, D13'ü (ordinal) veriyle destekliyor.
- **Anlamsız:** Gender (p=0.236), PerformanceRating (p=1.000), **DepartmentGroup (p=0.999, A–D hepsi ≈%16)**. DepartmentGroup gürültü olarak doğrulandı (D9).

**Karşılaşılan sorun:** Panellerin x eksenleri farklı ölçekteydi. DepartmentGroup çubukları dolu görünüp yanıltıyordu. Çözüm: `ax.set_xlim(0, 40)` ile ortak ölçek. **Ders:** Karşılaştırılacak panellerde eksen ortak olmalı.

**Rapor/Discussion için:**
> *Overtime was the strongest categorical predictor (30.5% vs. 10.3% attrition, χ² p < 10⁻²⁰), followed by job role (Sales Representatives 37.0%), marital status (single 25.4%) and business travel frequency (monotonically increasing from 7.8% to 25.2%). DepartmentGroup showed no association (p = 0.999) and was removed as noise.*

**Affan için:** DepartmentGroup silinsin (D9). Gender ve PerformanceRating tek başına anlamsız. Silmek ya da tutmak senin feature relevance kararın.
**Adnan için:** Discussion'da model feature importance sonuçlarını bu sıralamayla (OverTime > JobRole > MaritalStatus > BusinessTravel) karşılaştırabilirsin.

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/figures/f3_attrition_by_cat.png`, `outputs/tables/t_eda_categorical_chi2.csv`

**Sonraki adım:** 1.4c – sayısal değişkenler × Attrition, SurveyScore kontrolü.

---

### [17.12.2026] – Merve (Ü1) – EDA 1.4a Korelasyon ✅
**Ne yaptım:**
- `step4a_correlation()`: 25 sayısal + ordinal sütunun Pearson korelasyonu, en yüksek 12 çift, aykırı değerler dahil/hariç karşılaştırma, CompensationEstimate/MonthlyIncome oranı, ısı haritası → `outputs/figures/f2_corr_heatmap.png`. Table I'e "Consistency checks: 0 violations" satırı eklendi.

**Bulgular:**
- **Türetilmiş kopyalar:** CareerTenure ↔ YearsAtCompany r = 0.999. CompensationEstimate ↔ MonthlyIncome r = 0.849, ama 10 aykırı değer çıkarılınca **r = 1.000** (CompensationEstimate ≈ 1.5 × MonthlyIncome).
- **Pearson'un aykırı değer hassasiyeti:** 1.042 satırdan 10'u korelasyonu 1.00'den 0.85'e düşürüyor.
- **1.3c kararının ikinci kanıtı:** 10 aykırı satırda oran 0.09–0.68, normalde 1.50. CompensationEstimate gerçek maaştan hesaplanmış, MonthlyIncome sonradan bozulmuş.
- **Doğal ilişkiler** (korunacak): MonthlyIncome–JobLevel 0.81, TotalWorkingYears–JobLevel 0.78, YearsAtCompany–YearsWithCurrManager 0.77, YearsAtCompany–YearsInCurrentRole 0.76.

**Karar:** D8 veriyle kesinleşti. CompensationEstimate ve CareerTenure silinecek.

**Rapor için taslak cümle:**
> *Correlation analysis revealed two derived attributes: CareerTenure (r = 0.999 with YearsAtCompany; ≈ 2 × YearsAtCompany) and CompensationEstimate (≈ 1.5 × MonthlyIncome; r = 1.00 after excluding the 10 out-of-range incomes, 0.85 with them). Both were removed as redundant. Notably, in the 10 out-of-range rows the CompensationEstimate/MonthlyIncome ratio dropped from 1.5 to 0.09–0.68, independently confirming that these MonthlyIncome values are corrupted.*

**Rapor notu:** 25×25 ısı haritası IEEE sütununa sığmaz. 1.5'te sadece önemli sütunları gösteren küçük bir versiyonu hazırlanacak.

**Affan için:** `clean()` içinde CompensationEstimate ve CareerTenure silinsin (D8 ✅).

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/figures/f2_corr_heatmap.png`, `outputs/tables/t1_data_quality.csv`

**Sonraki adım:** 1.4b – kategorik değişkenlere göre ayrılma oranları.

---

### [17.12.2026] – Merve (Ü1) – EDA 1.3d Mantıksız değerler + Table I ✅ (1.3 tamamlandı)
**Ne yaptım:**
- `step3d_logic_and_summary()`: CareerTenure metin olarak okunup negatif ve "-0" değerleri sayıldı, 5 mantıksal tutarlılık kontrolü yapıldı, veri kalitesi özet tablosu oluşturuldu → `outputs/tables/t1_data_quality.csv` (rapordaki **Table I**). Sayılar koddan hesaplanıyor, elle yazılmıyor.

**Bulgular:**
- CareerTenure: 16 negatif (-1) + 14 "-0" = 30 geçersiz değer. Hepsi **YearsAtCompany = 0** olan satırlarda.
- CareerTenure ≈ **2 × YearsAtCompany** + küçük sapma (−2…+2). Negatifler 2×0 − 1 hesabından çıkıyor. Yani **türetilmiş ve bozulmuş bir kopya**, silinmesi öneriliyor (1.4'te korelasyonla kesinleşecek, D8).
- Tutarlılık kontrolleri: **0 ihlal**. Rapora "kontrol edildi, sorun yok" olarak girecek.

**Rapor notu:** Table I başlığı: *"Data quality issues in the raw dataset (1,499 records)"*, çünkü sayılar kopyalar silinmeden önceki ham veriye ait.

**Rapor için taslak cümle:**
> *CareerTenure contained 30 invalid entries (negative or "-0"), all for employees with zero years at the company; the attribute was found to be approximately twice YearsAtCompany with small random noise, i.e. a corrupted derived copy. Logical consistency checks between tenure-related attributes and age revealed no violations.*

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/tables/t1_data_quality.csv`

**Sonraki adım:** 1.4 – korelasyon ısı haritası (türetilmiş sütunların kanıtı) ve kategorik değişkenlere göre ayrılma oranları.

---

### [17.12.2026] – Merve (Ü1) – EDA 1.3c Aykırı değerler ✅
**Ne yaptım:**
- `step3c_outliers()`: tüm sayısal sütunlar için IQR sınırları ve aykırı sayısı, MonthlyIncome ve DistanceFromHome için en büyük 20 değer, boxplot → `outputs/figures/f_outliers_boxplot.png`.

**Bulgular:**
- IQR'ın işaretledikleri: TrainingTimesLastYear 242, YearsSinceLastPromotion 111, YearsAtCompany 108, CompensationEstimate 85, MonthlyIncome 77, CareerTenure 75, TotalWorkingYears 63, NumCompaniesWorked 55, YearsInCurrentRole 22, YearsWithCurrManager 15, DistanceFromHome 14.
- **Çoğu doğal:** kıdem/yıl sütunları sağa çarpık. TrainingTimesLastYear'da IQR çok dar (Q1=2, Q3=3), bu yüzden 0–6 arası normal değerler bile aykırı görünüyor.
- **Gerçek hatalar (sıçrama analizi):**
  - MonthlyIncome: 19.973 → **36.371** sıçraması. 10 değer (36.371–41.007). 17.000–20.000 arasındaki 67 değer doğal yüksek maaş.
  - DistanceFromHome: 29 → **75** sıçraması. 14 değer (75–86). 30–74 arasında hiç değer yok.
- **Ders:** IQR sadece aday gösterir. Karar veri dağılımına ve alan bilgisine göre verilir.

**Karar (D10):** Hatalı 24 değer **NaN yapılıp** diğer eksik değerlerle birlikte doldurulacak. Gerekçe: silmek satırdaki diğer doğru bilgiyi kaybettirir, clip uydurma değer üretir. Veriyi bozmamak ve yanlış sonuç üretmemek için en tarafsız yol bu.

**Rapor için taslak cümle:**
> *The IQR rule flagged 867 values, most of which reflect naturally right-skewed tenure and salary distributions. Inspecting the sorted values revealed clear discontinuities only in MonthlyIncome (19,973 → 36,371; 10 values) and DistanceFromHome (29 → 75; 14 values). These 24 values were treated as data-entry errors, set to missing and imputed, rather than deleted (which would discard valid information in other attributes) or clipped (which would introduce fabricated values).*

**Affan için:** `clean()` içinde `MonthlyIncome > 19999` ve `DistanceFromHome > 29` → NaN. Doldurma, diğer eksiklerle aynı pipeline'da (sadece train'e fit).

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/figures/f_outliers_boxplot.png`. Editör ayarları güncellendi (`pyrefly.toml`: `search-path=["code"]`, stub uyarıları kapalı; `.vscode/settings.json`: `extraPaths`).

**Sonraki adım:** 1.3d – mantıksız değerler + veri kalitesi özet tablosu (`t1_data_quality.csv`).

---

### [16.12.2026 gece] – Merve (Ü1) – EDA 1.3a Eksik değerler + 1.3b Kopya kayıtlar ✅
**Ne yaptım:**
- `step3a_missing()`: metin sütunlarının tüm değerlerini listeledim (gizli eksik kontrolü), eksik sayısı/oranı tablosu, iki maaş sütununun kesişimi, eksik/dolu satırlarda ayrılma oranı ve ki-kare testi.
- `step3b_duplicates()`: tamamen aynı satırlar ve tekrar eden EmployeeNumber.
- `load()` artık `na_values=["<undefined>"]` ile okuyor (D15).

**Bulgular:**
- **Gizli eksik değer:** `JobRole` = `"<undefined>"`, 74 satır (%4.9). `isna()` bunu yakalamıyordu. Dağılım: R&D 51, Sales 19, HR 4, yani Department + JobLevel'e göre tahmin edilebilir.
- Eksikler: MonthlyIncome 447 (%29.8), CompensationEstimate 447 (%29.8), DistanceFromHome 76 (%5.1), WorkLifeBalance 75 (%5.0), JobRole 74 (%4.9).
- MonthlyIncome ve CompensationEstimate **447 satırın tamamında birlikte** eksik (kesişim = 447). CompensationEstimate türetilmiş sütun şüphesi taşıyor, 1.4'te korelasyonla kontrol edilecek. MonthlyIncome'u doldurmak için kullanılamaz.
- **Eksiklik hedefle ilişkisiz:** ki-kare p-değerleri 0.435 / 0.164 / 0.874 / 0.389, hepsi > 0.05. DistanceFromHome'daki 0.224'e karşı 0.157 farkı küçük örneklemden (76 satır) kaynaklanan şans eseri bir fark olabilir. Bu yüzden basit doldurma (medyan/mod) savunulabilir.
- **Kopya:** 29 tamamen aynı satır (26 No, 3 Yes), tekrar eden 29 EmployeeNumber ile birebir aynı.

**Rapor için taslak cümleler:**
> *Missing values were found in MonthlyIncome and CompensationEstimate (29.8%, always in the same rows), DistanceFromHome (5.1%), WorkLifeBalance (5.0%), and JobRole, where 74 entries were encoded as "<undefined>" (hidden missing values). Chi-square tests showed no significant association between missingness and attrition (all p > 0.05), supporting simple median/mode imputation.*
> *29 exact duplicate records were removed before the train/test split to prevent identical samples from appearing in both sets.*

**Affan için:** Eksiklik hedefle ilişkisiz olduğu için basit doldurma (medyan/mod) yeterli görünüyor. JobRole için seçenekler D15'te.

**Değişen dosyalar:** `code/eda.py`

**Sonraki adım:** 1.3c – aykırı değerler (boxplot + IQR).

---

### [16.12.2026 gece] – Merve (Ü1) – Editör ayarı (kırmızı çizgi sorunu)
**Sorun:** Kod terminalde sorunsuz çalışıyordu, ama editörde `import scipy` / `pandas` satırlarının altı kırmızıyla çiziliydi ("Cannot find module").
**Sebep:** Bilgisayarda iki Python vardı. Terminal 3.14'ü kullanıyordu, editörün denetleyicisi (Antigravity → Pyrefly) ise PATH'teki `python3` üzerinden Microsoft Store'daki 3.12'yi buluyordu. Kütüphaneler 3.12'de kurulu değildi.
**Çözüm:** Proje klasörüne iki ayar dosyası eklendi, ardından `Ctrl+Shift+P → Developer: Reload Window`:
- `.vscode/settings.json` → `"python.defaultInterpreterPath": "C:\\Python314\\python.exe"`
- `pyrefly.toml` → `python-interpreter-path = "C:/Python314/python.exe"`

⚠️ **Affan, Ertuğrul, Adnan:** Bu iki dosyadaki yol **Merve'nin bilgisayarına** ait. Sizde Python başka bir yerdeyse terminalde `python -c "import sys; print(sys.executable)"` komutuyla kendi yolunuzu bulup bu dosyalara yazın. Kırmızı çizgi sadece görsel bir uyarıdır, kodun çalışmasını etkilemez.

---

### [16.12.2026 akşam] – Merve (Ü1) – EDA 1.2 Sınıf dağılımı ✅
**Ne yaptım:**
- `step2_class_distribution()` fonksiyonunu ekledim. Sayıları, yüzdeleri ve çoğunluk sınıfı accuracy'sini yazdırıyor, `outputs/figures/f1_class_dist.png` grafiğini çiziyor.

**Bulgular:**
- No 1259 (%84.0), Yes 240 (%16.0). Dengesiz, yaklaşık 5,2:1 (orta düzey dengesizlik).
- Herkese "No" diyen model accuracy = **0.840** alıyor ama recall = 0. Bu yüzden accuracy tek başına yanıltıcı (D6'yı destekliyor).

**Karşılaşılan sorun (grafik çizen herkes için önemli):**
- İlk sürümde seaborn `countplot` çubukları verideki ilk görünme sırasına göre çizdi (ilk satır "Yes"). Yüzde etiketleri ters çubuklara yazıldı. `ax.bar(order, ...)` ile sıra elle verilerek ve etiketler isimle (`pct["No"]`) eşlenerek düzeltildi.
- **Ders:** Her grafikteki sayıyı terminal çıktısıyla karşılaştırın.

**Rapor için taslak cümle:**
> *The target is imbalanced (84.0% No vs. 16.0% Yes, ≈5:1). A trivial classifier predicting "No" for all employees reaches 84% accuracy while detecting none of the leavers; therefore F1-score and recall of the minority class are used as primary metrics.*

**Affan ve Ertuğrul için not:** Dengeleme (class_weight / SMOTE / eşik ayarı) **sadece eğitim verisine** uygulanmalı. Test seti %84/%16 oranında kalmalı (bkz. D5).

**Değişen/oluşan dosyalar:** `code/eda.py`, `outputs/figures/f1_class_dist.png`

**Sonraki adım:** EDA 1.3 – veri kalitesi (eksik, kopya, aykırı, mantıksız değerler).

---

### [16.12.2026 akşam] – Merve (Ü1) – EDA 1.1 Genel tanıma ✅
**Ne yaptım:**
- `code/eda.py` dosyasını oluşturdum: `load()` ve `step1_overview()` (info, describe, sütun özeti: dtype / n_unique / n_missing).
- 39 sütunu türlerine göre sınıflandırıp `COLS_*` listeleri olarak koda yazdım. Kontrol: 39/39, eksik ve fazla sütun yok.

**Bulgular:**
- Eksik değerler: MonthlyIncome 447, CompensationEstimate 447 (sayılar aynı, aynı satırlar mı? 1.3'te bakılacak), DistanceFromHome 76, WorkLifeBalance 75.
- Sabit sütunlar: EmployeeCount, Over18, StandardHours (n_unique = 1).
- `EmployeeNumber` n_unique = 1470 < 1499 satır, yani kopya kayıt olabilir (1.3'te bakılacak).
- MonthlyIncome ve DistanceFromHome için max değeri %75 değerinin çok üstünde: aykırı değer şüphesi (1.3'te boxplot).
- CareerTenure negatif (-1) ve "-0" değerleri içeriyor, kariyer süresi negatif olamaz, yani veri hatası.

**Sütun türleri (Affan'ın preprocessing kodu için):**

| Grup | Sütunlar | Önerilen encoding |
|---|---|---|
| Kimlik / sabit (4) | EmployeeCount, Over18, StandardHours, EmployeeNumber | Silinir |
| İkili (3) | Gender, OverTime, PerformanceRating (yalnızca 3/4) | Tek 0/1 sütun |
| Nominal (5) | Department, EducationField, JobRole, MaritalStatus, DepartmentGroup | One-hot |
| Ordinal (9) | BusinessTravel (0/1/2 eşlemesi, D13), Education, EnvironmentSatisfaction, JobInvolvement, JobLevel, JobSatisfaction, RelationshipSatisfaction, StockOptionLevel, WorkLifeBalance | Sıra korunur (sayı olarak) |
| Sayısal (17) | Age, DailyRate, DistanceFromHome, HourlyRate, MonthlyIncome, MonthlyRate, NumCompaniesWorked, PercentSalaryHike, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager, CompensationEstimate*, CareerTenure*, SurveyScore* | Ölçekleme (KNN için) |
| Hedef | Attrition (Yes=1 / No=0) | Hiçbir özellik listesine girmez (leakage) |

\* Türüne göre sayısal; modelde kalıp kalmayacağı 1.3/1.4 bulgularına göre belirlenecek.

**Aldığım kararlar:** D12, D13, D14 (Karar Kaydı'na eklendi).

**Değişen/oluşan dosyalar:** `code/eda.py`

**Sonraki adım:** EDA 1.2 – sınıf dağılımı ve `f1_class_dist.png`.

---

### [16.12.2026 akşam] – Merve (Ü1) – Ortam kurulumu
**Ne yaptım:**
- `code/`, `outputs/figures`, `outputs/tables`, `outputs/models`, `report/` klasörlerini oluşturdum.
- `code/requirements.txt` dosyasını yazdım (pandas, numpy, scikit-learn, imbalanced-learn, matplotlib, seaborn, joblib) ve kütüphaneleri kurdum.
- `code/config.py` dosyasını yazdım: ortak yollar (`DATA_PATH`, `FIG_DIR`, `TABLE_DIR`, `MODEL_DIR`), `TARGET`, `RANDOM_STATE=42`, `TEST_SIZE=0.2`, `CV_FOLDS=5`.

**Bulgular / sayılar:**
- Sürümler: Python 3.14.4, pandas 3.1.2, scikit-learn 1.10.0.
- Veri okunuyor: `(1499, 39)`.

**Karşılaştığım sorunlar (siz de yaşayabilirsiniz):**
- VS Code'da "New File" dosyayı o an seçili olan klasörde oluşturuyor. `requirements.txt` yanlışlıkla `IDM` klasörüne kaydedilmişti, `code/` içine taşıdım.
- `python -c "import config ..."` komutu yalnızca terminal `code/` klasöründeyken çalışıyor. Önce `cd C:\...\IDM\code`, sonra komut.

**Değişen/oluşan dosyalar:** `code/requirements.txt`, `code/config.py`, klasörler.

**Sonraki adım:**
- EDA 1.1'e (veriyi tanıma, `code/eda.py`) başlıyorum.
- Affan, Ertuğrul, Adnan: kurulum için `cd IDM` sonra `python -m pip install -r code\requirements.txt` yeterli.

---

### [16.12.2026] – Kurulum (Claude ile planlama oturumu)
**Ne yapıldı:**
- Yönerge (`Project_IDM_2026.docx`) okundu. Gemini (`GEMINI.md`) ve ChatGPT (`GPT.md`) önerileri karşılaştırıldı, birleştirilmiş strateji `claude.md` dosyasına yazıldı.
- Veri setine ön bakış yapıldı (standart kütüphaneyle, henüz pandas kurulu değildi).
- `YAPILACAKLAR.md` ve bu günlük oluşturuldu. Grup 4 kişi, her üye yönergedeki bir ana yapıdan sorumlu.

**Ön bulgular (Ü1 ve Ü2 kendi koduyla doğrulamalı):**
- 1499 satır, 39 sütun. Attrition: No 1259, Yes 240 (%16), yani dengesiz.
- 29 tamamen aynı satır.
- Sabit sütunlar: EmployeeCount, Over18, StandardHours.
- Eksik: MonthlyIncome 447, CompensationEstimate 447 (aynı satırlar), DistanceFromHome 76, WorkLifeBalance 75.
- CompensationEstimate ≈ 1.5×MonthlyIncome (r=0.85). CareerTenure ≈ 2×YearsAtCompany (r=0.999), "-0" ve -1 değerleri içeriyor.
- MonthlyIncome–JobLevel r=0.81, bu yüzden imputation için JobLevel kullanılabilir.
- DepartmentGroup: her grupta ayrılma oranı yaklaşık %16, yani ilişkisiz. SurveyScore memnuniyet değişkenleriyle r≈0.01.
- Aykırı: MonthlyIncome > 20000 olan 10 kayıt, DistanceFromHome > 29 olan 14 kayıt.
- Güçlü sinyaller: OverTime=Yes %30.5 (No: %10.3), Single %25, Travel_Frequently %25.

**Merve'nin çalışma yöntemi:** Merve, Claude'dan işi doğrudan yapmasını değil, adımları anlatıp denenecek kodu vermesini istedi. Kodu kendisi çalıştırıp yorumluyor. Diğer üyeler de isterse aynı şekilde çalışabilir. AI beyanında bu kullanım şekli belirtilmeli.

**Not:** Bu kayıttaki bulgular ön bulgulardır. Her üye kendi bölümünde bunları doğrulamalı ya da farklı sonuç bulursa günlüğe yazmalı. Planın tamamı öneri niteliğindedir (bkz. Karar Kaydı ve Ekip Görüşleri).

**Sonraki adım:**
- Affan, Ertuğrul ve Adnan: önerilere göz atıp "Ekip Görüşleri" bölümüne fikirlerini yazabilir.
- Q1–Q4 sorularını birlikte cevaplayalım, Ekip tablosundaki eksikleri dolduralım.
- Ortam kurulumu (YAPILACAKLAR Bölüm 0).
