# Introduction to Data Mining – Project 2026: Employee Attrition

YTÜ Introduction to Data Mining dersi grup projesi. Bir çalışanın işten ayrılıp ayrılmayacağını (`Attrition`: Yes/No) tahmin eden **ikili sınıflandırma** çalışması. Kullanılan veri, değiştirilmiş IBM HR Attrition veri seti.

**Son teslim:** 21 Aralık 2026, 09:00 · Rapor: IEEE çift sütun, en fazla 4 sayfa (.docx) + kod

## 👥 Ekip ve roller

| Rol | Kişi | Kod dosyası |
|---|---|---|
| Ü1 – Dataset Exploration & EDA | Merve | `code/eda.py` ✅ |
| Ü2 – Data Preprocessing | Affan | `code/preprocessing.py` ✅ |
| Ü3 – Classification | Ertuğrul | `code/models.py` |
| Ü4 – Model Evaluation | Adnan | `code/evaluation.py` |

## 📖 Başlamadan önce okuyun (sırayla)

1. **[PROJE_GUNLUGU.md](PROJE_GUNLUGU.md):** Projenin ortak hafızası. Durum panosu, ilerleme çubukları, **Karar Kaydı (D1–D15)**, açık sorular, kim ne yaptı.
2. **[YAPILACAKLAR.md](YAPILACAKLAR.md):** Her rol için ayrıntılı görev listesi ve önerilen fonksiyon adları (arayüz).
3. **[EDA_CALISMA_KAYDI.md](EDA_CALISMA_KAYDI.md):** EDA'nın tam kaydı. Bulgular, kararlar ve kanıtlar.
   - **Affan:** Bölüm 14'te `clean()` için hazır 9 maddelik liste var.
   - **Ertuğrul ve Adnan:** Bölüm 0, 12 ve 14.
4. [claude.md](claude.md): Genel strateji (Gemini, GPT ve Claude önerilerinin karşılaştırması).

> Dosyalardaki kararların hepsi **öneri**. Değiştirmek isterseniz gerekçesiyle birlikte `PROJE_GUNLUGU.md` dosyasına yazın.

## ⚙️ Kurulum

```bash
git clone https://github.com/merveyucets/introduction_to_data_mining_project.git
cd introduction_to_data_mining_project
python -m pip install -r code/requirements.txt
```

Test (sonuç `(1499, 39)` olmalı):
```bash
cd code
python -c "import config, pandas as pd; print(pd.read_csv(config.DATA_PATH).shape)"
```

EDA'yı çalıştırmak için (tüm figür ve tabloları `outputs/` klasörüne yeniden üretir):
```bash
cd code
python eda.py
```

> ⚠️ **Editör ayarı:** `.vscode/settings.json` ve `pyrefly.toml` dosyalarındaki Python yolu (`C:\Python314\python.exe`) Merve'nin bilgisayarına ait. Editörde kırmızı çizgi görürseniz `python -c "import sys; print(sys.executable)"` komutuyla kendi yolunuzu bulup bu iki dosyaya yazın. Kodun çalışmasını etkilemez.

## 📁 Klasör yapısı

```
├── code/                  # Tüm Python kodu (komutları bu klasörden çalıştırın)
│   ├── config.py          # Ortak ayarlar: veri yolu, RANDOM_STATE=42, TEST_SIZE=0.2 …
│   ├── requirements.txt
│   └── eda.py             # Ü1 – tamamlandı
├── outputs/
│   ├── figures/           # fig*.png = rapora girecek figürler, f*.png = keşif grafikleri
│   ├── tables/            # t1_data_quality.csv = rapordaki Table I
│   └── models/            # eğitilmiş modeller (git'e eklenmez)
├── report/                # Rapor bölüm taslakları
├── Project_IDM_2026/      # Ödev yönergesi + veri seti
└── courses/               # Ders notları
```

## 🔄 Git ile çalışma önerisi

```bash
git pull                          # çalışmaya başlamadan önce güncel hali al
# ... kendi dosyanda çalış ...
git add code/preprocessing.py PROJE_GUNLUGU.md
git commit -m "Ü2: clean() ve split() eklendi"
git pull                          # göndermeden önce tekrar güncelle
git push
```

- Herkes ağırlıklı olarak **kendi kod dosyasında** çalışırsa çakışma (conflict) olmaz.
- `PROJE_GUNLUGU.md` dosyasını herkes düzenleyeceği için **göndermeden önce mutlaka `git pull`** yapın. Kendi kaydınızı "Günlük" bölümünün en üstüne ekleyin.
- Çakışma olursa dosyayı açın, `<<<<<<<` ile `>>>>>>>` arasındaki iki versiyonu birleştirin, sonra `git add` + `git commit` yapın.

## 📊 Durum (17.12.2026)

EDA (Ü1) büyük ölçüde tamamlandı: 1.1–1.4 bitti, 1.5'te rapor taslakları kaldı. Güncel ilerleme için [PROJE_GUNLUGU.md](PROJE_GUNLUGU.md) → Durum Panosu.
