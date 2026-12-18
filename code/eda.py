"""Ü1 – Dataset Exploration & EDA (Merve).
Çalıştırma:  cd code  →  python eda.py
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")              # grafikleri ekrana değil dosyaya çizer
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency, mannwhitneyu

import config
import numpy as np

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 50)
pd.set_option("display.max_rows", 100)

# ---- Sütun türleri (Ü1 → Ü2'ye girdi) ----
COLS_ID_CONST = ["EmployeeCount", "Over18", "StandardHours",   # sabit (n_unique = 1)
                 "EmployeeNumber"]                             # kimlik (etiket, ölçüm değil)
COLS_BINARY   = ["Gender", "OverTime",
                 "PerformanceRating"]   # yalnızca 3 ve 4 değerleri var
COLS_NOMINAL  = ["Department", "EducationField", "JobRole",
                 "MaritalStatus", "DepartmentGroup"]   # metin, sırasız, 3 ve üzeri değer
COLS_ORDINAL  = [
    "BusinessTravel",   # Non-Travel=0 < Travel_Rarely=1 < Travel_Frequently=2 (Ü2 bu eşlemeyi uygulamalı)
    "Education", "EnvironmentSatisfaction", "JobInvolvement", "JobLevel",
    "JobSatisfaction", "RelationshipSatisfaction", "StockOptionLevel", "WorkLifeBalance"
]   # 1–4 / 1–5 gibi sıralı puanlar
COLS_NUMERIC  = [
    "Age", "DailyRate", "DistanceFromHome", "HourlyRate",
    "MonthlyIncome", "MonthlyRate", "NumCompaniesWorked", "PercentSalaryHike",
    "TotalWorkingYears", "TrainingTimesLastYear", "YearsAtCompany",
    "YearsInCurrentRole", "YearsSinceLastPromotion", "YearsWithCurrManager",
    "CompensationEstimate", "CareerTenure", "SurveyScore"   # bu üçü 1.3/1.4'te incelenecek
]   # sürekli sayılar
TARGET_COL    = "Attrition"


def load():
    return pd.read_csv(config.DATA_PATH, na_values=["<undefined>"])


def step1_overview(df):
    print("=" * 60, "\nADIM 1.1 – GENEL TANIMA\n" + "=" * 60)
    print("Boyut (satır, sütun):", df.shape)
    print()
    df.info()
    print("\nSayısal özet:")
    print(df.describe().T.round(2))

    summary = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "n_unique": df.nunique(),
        "n_missing": df.isna().sum(),
        "example": df.iloc[0],
    })
    print("\nSütun özeti:")
    print(summary)
    return summary


def step2_class_distribution(df):
    print("=" * 60, "\nADIM 1.2 – SINIF DAĞILIMI\n" + "=" * 60)
    counts = df[TARGET_COL].value_counts()
    pct = df[TARGET_COL].value_counts(normalize=True) * 100
    table = pd.DataFrame({"count": counts, "percent": pct.round(1)})
    print(table)

    # Hiçbir şey öğrenmeden herkese "kalır (No)" diyen bir modelin accuracy'si:
    majority_acc = counts.max() / counts.sum()
    print(f"\nÇoğunluk sınıfı tahmini accuracy = {majority_acc:.3f}")

    order = ["No", "Yes"]                      # sırayı kendimiz belirliyoruz
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    bars = ax.bar(order, counts[order], color=["#4C72B0", "#DD8452"])
    for bar, label in zip(bars, order):        # her çubuk kendi etiketiyle eşleşiyor
        ax.annotate(f"{counts[label]} ({pct[label]:.1f}%)",
                    (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    ha="center", va="bottom", fontsize=8)
    ax.set_title("Class distribution of Attrition", fontsize=9)
    ax.set_xlabel("Attrition")
    ax.set_ylabel("Number of employees")
    ax.set_ylim(0, counts.max() * 1.15)
    fig.savefig(config.FIG_DIR / "f1_class_dist.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Kaydedildi: outputs/figures/f1_class_dist.png")
    return table


def step3a_missing(df):
    print("=" * 60, "\nADIM 1.3a – EKSİK DEĞERLER\n" + "=" * 60)
    # 1) Gizli eksik değer var mı? Metin sütunlarının tüm değerlerine bak
    text_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]
    for col in text_cols:
        print(f"{col:16s} → {sorted(df[col].dropna().unique())}")

    # 2) Sütun bazında eksik sayısı ve oranı
    miss = df.isna().sum()
    miss = miss[miss > 0].sort_values(ascending=False)
    table = pd.DataFrame({"n_missing": miss,
                          "percent": (miss / len(df) * 100).round(1)})
    print("\n", table)

    # 3) İki maaş sütunu aynı satırlarda mı eksik?
    both = (df["MonthlyIncome"].isna() & df["CompensationEstimate"].isna()).sum()
    print("\nMonthlyIncome VE CompensationEstimate birlikte eksik olan satır:", both)

    # 4) Eksiklik hedefle ilişkili mi? (eksik olan vs dolu olan satırlarda ayrılma oranı)
    print(f"\nGenel ayrılma oranı: {(df[TARGET_COL] == 'Yes').mean():.3f}")
    for col in table.index:
        is_na = df[col].isna()
        r_na = (df.loc[is_na, TARGET_COL] == "Yes").mean()
        r_ok = (df.loc[~is_na, TARGET_COL] == "Yes").mean()
        print(f"{col:22s} eksik satırlarda: {r_na:.3f}   dolu satırlarda: {r_ok:.3f}")

    # 5) Fark istatistiksel olarak anlamlı mı? (ki-kare testi, p < 0.05 → anlamlı)
    print()
    for col in table.index:
        p = chi2_contingency(pd.crosstab(df[col].isna(), df[TARGET_COL]))[1]
        print(f"{col:22s} ki-kare p-değeri = {p:.3f}")
    return table


def step3b_duplicates(df):
    print("=" * 60, "\nADIM 1.3b – KOPYA KAYITLAR\n" + "=" * 60)
    n_dup_rows = df.duplicated().sum()
    n_dup_ids = df["EmployeeNumber"].duplicated().sum()
    print("Tamamen aynı satır sayısı        :", n_dup_rows)
    print("Tekrar eden EmployeeNumber sayısı:", n_dup_ids)

    # Örnek: aynı numaralı kayıtları yan yana göster
    dups = df[df["EmployeeNumber"].duplicated(keep=False)].sort_values("EmployeeNumber")
    print("\nÖrnek kopya kayıtlar:")
    print(dups[["EmployeeNumber", "Age", "Attrition", "JobRole", "MonthlyIncome"]].head(6))

    print("\nKopyaların sınıf dağılımı:", df[df.duplicated()][TARGET_COL].value_counts().to_dict())
    return n_dup_rows


def step3c_outliers(df):
    print("=" * 60, "\nADIM 1.3c – AYKIRI DEĞERLER (IQR)\n" + "=" * 60)
    rows = []
    for col in COLS_NUMERIC:
        s = df[col].dropna()
        q1, q3 = s.quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        n_out = ((s < low) | (s > high)).sum()
        rows.append({"column": col, "Q1": q1, "Q3": q3, "upper": high,
                     "max": s.max(), "n_outliers": n_out})
    table = pd.DataFrame(rows).set_index("column").round(1)
    print(table.sort_values("n_outliers", ascending=False))

    # Doğal kuyruk mu, kopuk sıçrama mı? En büyük 20 değere bak
    for col in ["MonthlyIncome", "DistanceFromHome"]:
        print(f"\n{col} – en büyük 20 değer:")
        print(sorted(df[col].dropna())[-20:])

    # Boxplot: en şüpheli iki sütun
    fig, axes = plt.subplots(1, 2, figsize=(7, 2.2))
    for ax, col in zip(axes, ["MonthlyIncome", "DistanceFromHome"]):
        sns.boxplot(x=df[col], ax=ax, color="#4C72B0", fliersize=3)
        ax.set_title(col, fontsize=9)
        ax.set_xlabel("")
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "f_outliers_boxplot.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nKaydedildi: outputs/figures/f_outliers_boxplot.png")
    return table

def step3d_logic_and_summary(df):
    print("=" * 60, "\nADIM 1.3d – MANTIKSIZ DEĞERLER + ÖZET TABLO\n" + "=" * 60)

    # 1) CareerTenure: metin olarak oku, yoksa "-0" sayıya dönüşüp kaybolur
    raw = pd.read_csv(config.DATA_PATH, dtype={"CareerTenure": str})
    n_neg = int((pd.to_numeric(raw["CareerTenure"]) < 0).sum())
    n_negzero = int((raw["CareerTenure"] == "-0").sum())
    print(f"CareerTenure negatif: {n_neg}   '-0' yazılmış: {n_negzero}")
    print(df.loc[df["CareerTenure"] < 0,
                 ["CareerTenure", "YearsAtCompany", "TotalWorkingYears"]].head(8))

    # 2) Mantıksal tutarlılık kontrolleri (her biri 0 çıkmalı)
    checks = {
        "YearsAtCompany > TotalWorkingYears":       (df["YearsAtCompany"] > df["TotalWorkingYears"]).sum(),
        "YearsInCurrentRole > YearsAtCompany":      (df["YearsInCurrentRole"] > df["YearsAtCompany"]).sum(),
        "YearsWithCurrManager > YearsAtCompany":    (df["YearsWithCurrManager"] > df["YearsAtCompany"]).sum(),
        "YearsSinceLastPromotion > YearsAtCompany": (df["YearsSinceLastPromotion"] > df["YearsAtCompany"]).sum(),
        "Age - TotalWorkingYears < 14 (çok erken işe başlama)": ((df["Age"] - df["TotalWorkingYears"]) < 14).sum(),
    }
    print("\nTutarlılık kontrolleri (ihlal sayısı):")
    for name, n in checks.items():
        print(f"  {name:55s}: {n}")

    # 3) Veri kalitesi özet tablosu (rapordaki Table I)
    n = len(df)
    def pct(k):
        return f"{k} ({k / n * 100:.1f}%)"
    rows = [
        ("Duplicate records", "all attributes", str(df.duplicated().sum()), "Removed before train/test split"),
        ("Constant attributes", "EmployeeCount, Over18, StandardHours", "3 columns", "Dropped"),
        ("Identifier", "EmployeeNumber", "1 column", "Dropped"),
        # Kanıt değerleri 1.4a–c çıktılarından (elle yazıldı): r, χ² p, Mann-Whitney p
        ("Derived (redundant)", "CareerTenure (r = 0.999 with YearsAtCompany), CompensationEstimate (≈1.5 × MonthlyIncome)", "2 columns", "Dropped"),
        ("Noise (uninformative)", "DepartmentGroup (χ² p = 0.999), SurveyScore (Mann-Whitney p = 0.74)", "2 columns", "Dropped"),
        ("Missing values", "MonthlyIncome", pct(df["MonthlyIncome"].isna().sum()), "Imputed (fitted on training set)"),
        ("Missing values", "CompensationEstimate", pct(df["CompensationEstimate"].isna().sum()), "Attribute dropped (derived)"),
        ("Missing values", "DistanceFromHome", pct(df["DistanceFromHome"].isna().sum()), "Imputed"),
        ("Missing values", "WorkLifeBalance", pct(df["WorkLifeBalance"].isna().sum()), "Imputed"),
        ("Hidden missing", 'JobRole = "<undefined>"', pct(df["JobRole"].isna().sum()), "Treated as missing, imputed"),
        ("Out-of-range", "MonthlyIncome > 19,999", str((df["MonthlyIncome"] > 19999).sum()), "Set to missing, imputed"),
        ("Out-of-range", "DistanceFromHome > 29", str((df["DistanceFromHome"] > 29).sum()), "Set to missing, imputed"),
        ("Invalid values", 'CareerTenure < 0 or "-0"', str(n_neg + n_negzero), "Attribute dropped (derived)"),
        ("Consistency checks", "tenure attributes vs. age", f"{sum(checks.values())} violations", "No action needed"),
    ]
    summary = pd.DataFrame(rows, columns=["Issue", "Attribute(s)", "Count", "Action"])
    print("\n", summary.to_string(index=False))
    summary.to_csv(config.TABLE_DIR / "t1_data_quality.csv", index=False)
    print("\nKaydedildi: outputs/tables/t1_data_quality.csv")
    return summary

def step4a_correlation(df):
    print("=" * 60, "\nADIM 1.4a – KORELASYON\n" + "=" * 60)
    # Sayısal + ordinal (sayı olanlar; BusinessTravel metin olduğu için dışarıda kalır)
    cols = [c for c in COLS_NUMERIC + COLS_ORDINAL if pd.api.types.is_numeric_dtype(df[c])]
    corr = df[cols].corr()

    # 1) En güçlü ilişkili 12 çift (matrisin sadece üst üçgeni → her çift bir kez)
    upper = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    pairs = upper.stack().sort_values(key=abs, ascending=False)
    print("En yüksek |r| değerine sahip 12 çift:")
    print(pairs.head(12).round(3))

    # 2) Aykırı değerler korelasyonu nasıl etkiliyor?
    ok = df["MonthlyIncome"] <= 19999
    r_all = df["MonthlyIncome"].corr(df["CompensationEstimate"])
    r_clean = df.loc[ok, "MonthlyIncome"].corr(df.loc[ok, "CompensationEstimate"])
    print(f"\nr(MonthlyIncome, CompensationEstimate) tüm veri       : {r_all:.3f}")
    print(f"r(MonthlyIncome, CompensationEstimate) aykırılar hariç: {r_clean:.3f}")
    ratio = df["CompensationEstimate"] / df["MonthlyIncome"]
    print("CompensationEstimate / MonthlyIncome oranı (normal satırlar):",
          ratio[ok].describe()[["mean", "min", "max"]].round(2).to_dict())
    print("Aynı oran, MonthlyIncome > 19999 olan 10 satırda:", ratio[~ok].dropna().round(2).tolist())

    # 3) Isı haritası (alt üçgen)
    mask = np.triu(np.ones_like(corr, dtype=bool))
    fig, ax = plt.subplots(figsize=(7, 6))
    sns.heatmap(corr, mask=mask, cmap="RdBu_r", vmin=-1, vmax=1, center=0,
                linewidths=0.3, cbar_kws={"shrink": 0.7, "label": "Pearson r"}, ax=ax)
    ax.tick_params(labelsize=6)
    ax.set_title("Correlation matrix of numeric and ordinal attributes", fontsize=9)
    fig.savefig(config.FIG_DIR / "f2_corr_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nKaydedildi: outputs/figures/f2_corr_heatmap.png")
    return pairs
def step4b_categorical(df):
    print("=" * 60, "\nADIM 1.4b – KATEGORİK DEĞİŞKENLER vs ATTRITION\n" + "=" * 60)
    overall = (df[TARGET_COL] == "Yes").mean() * 100
    cat_cols = COLS_BINARY + COLS_NOMINAL + ["BusinessTravel"]

    rows = []
    for col in cat_cols:
        tab = pd.crosstab(df[col], df[TARGET_COL])
        p = chi2_contingency(tab)[1]
        rates = tab["Yes"] / tab.sum(axis=1) * 100
        rows.append({"column": col, "p_value": p,
                     "lowest_%": rates.min(), "highest_%": rates.max(),
                     "spread_%": rates.max() - rates.min()})
        print(f"\n{col}  (ki-kare p = {p:.2e})")
        print(rates.round(1).sort_values(ascending=False).to_string())

    table = pd.DataFrame(rows).set_index("column").sort_values("p_value")
    print("\nÖZET (en anlamlıdan en anlamsıza):")
    print(table.round(4).to_string())
    table.round(4).to_csv(config.TABLE_DIR / "t_eda_categorical_chi2.csv")

    # Grafik: 6 değişken, her birinde kategori başına ayrılma oranı
    plot_cols = ["OverTime", "MaritalStatus", "BusinessTravel",
                 "JobRole", "Department", "DepartmentGroup"]
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.6))
    for ax, col in zip(axes.flat, plot_cols):
        rates = (df.groupby(col)[TARGET_COL]
                   .apply(lambda s: (s == "Yes").mean() * 100).sort_values())
        ax.barh(rates.index.astype(str), rates.values, color="#DD8452")
        ax.axvline(overall, color="gray", ls="--", lw=0.8)   # genel oran (%16)
        ax.set_title(col, fontsize=8)
        ax.set_xlabel("Attrition rate (%)", fontsize=6)
        ax.tick_params(labelsize=6)
    fig.suptitle("Attrition rate by category (dashed line = overall 16%)", fontsize=9)
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "f3_attrition_by_cat.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nKaydedildi: outputs/figures/f3_attrition_by_cat.png")
    return table

def step4c_numeric(df):
    print("=" * 60, "\nADIM 1.4c – SAYISAL DEĞİŞKENLER vs ATTRITION\n" + "=" * 60)
    d = df.copy()
    # 1.3c kararı (D10): hatalı değerleri analizde de NaN say, yoksa medyanlar bozulur
    d.loc[d["MonthlyIncome"] > 19999, "MonthlyIncome"] = np.nan
    d.loc[d["DistanceFromHome"] > 29, "DistanceFromHome"] = np.nan

    is_yes = d[TARGET_COL] == "Yes"
    cols = [c for c in COLS_NUMERIC + COLS_ORDINAL if pd.api.types.is_numeric_dtype(d[c])]
    rows = []
    for col in cols:
        yes, no = d.loc[is_yes, col].dropna(), d.loc[~is_yes, col].dropna()
        rows.append({"column": col, "median_Yes": yes.median(), "median_No": no.median(),
                     "p_value": mannwhitneyu(yes, no).pvalue})
    table = pd.DataFrame(rows).set_index("column").sort_values("p_value")
    print(table.to_string(formatters={"p_value": "{:.1e}".format}))
    table.to_csv(config.TABLE_DIR / "t_eda_numeric_mannwhitney.csv")

    # Grafik: 6 değişkenin sınıflara göre dağılımı
    plot_cols = ["Age", "MonthlyIncome", "TotalWorkingYears",
                 "YearsAtCompany", "StockOptionLevel", "SurveyScore"]
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.2))
    for ax, col in zip(axes.flat, plot_cols):
        sns.boxplot(data=d, x=TARGET_COL, y=col, order=["No", "Yes"],
                    hue=TARGET_COL, hue_order=["No", "Yes"],
                    palette=["#4C72B0", "#DD8452"], legend=False, fliersize=2, ax=ax)
        p = table.loc[col, "p_value"]
        ax.set_title(f"{col}\n(p = {p:.1e})", fontsize=8)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.tick_params(labelsize=7)
    fig.suptitle("Numeric attributes by Attrition (Mann-Whitney U)", fontsize=9)
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "f4_numeric_by_class.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nKaydedildi: outputs/figures/f4_numeric_by_class.png")
    return table

def step5_report_figures(df):
    print("=" * 60, "\nADIM 1.5a – RAPOR FİGÜRLERİ\n" + "=" * 60)
    is_yes = df[TARGET_COL] == "Yes"
    overall = is_yes.mean() * 100

    # ---- Fig. 1: sınıf dağılımı + en güçlü 3 kategorik değişken (tek sütun genişliği) ----
    fig, axes = plt.subplots(2, 2, figsize=(3.5, 3.2))

    ax = axes[0, 0]
    counts = df[TARGET_COL].value_counts()[["No", "Yes"]]          # sıra isimle sabit
    bars = ax.bar(counts.index, counts.values, color=["#4C72B0", "#DD8452"])
    for bar, v in zip(bars, counts.values):
        ax.annotate(f"{v}\n({v / len(df) * 100:.0f}%)",
                    (bar.get_x() + bar.get_width() / 2, v), ha="center", va="bottom", fontsize=5)
    ax.set_ylim(0, counts.max() * 1.4)
    ax.set_ylabel("Employees", fontsize=5)
    ax.set_title("(a) Class distribution", fontsize=6)

    panels = [("OverTime", ["No", "Yes"], ["No", "Yes"], "(b) OverTime"),
              ("MaritalStatus", ["Divorced", "Married", "Single"],
               ["Divorced", "Married", "Single"], "(c) Marital status"),
              ("BusinessTravel", ["Non-Travel", "Travel_Rarely", "Travel_Frequently"],
               ["None", "Rarely", "Frequently"], "(d) Business travel")]
    for ax, (col, order, labels, title) in zip([axes[0, 1], axes[1, 0], axes[1, 1]], panels):
        rates = is_yes.groupby(df[col]).mean().reindex(order) * 100  # sıra isimle sabit
        ax.bar(labels, rates.values, color="#DD8452")
        ax.axhline(overall, color="gray", ls="--", lw=0.6)
        for i, v in enumerate(rates.values):
            ax.annotate(f"{v:.0f}%", (i, v), ha="center", va="bottom", fontsize=5)
        ax.set_ylim(0, 40)                                          # 3 panel aynı ölçek
        ax.set_ylabel("Attrition (%)", fontsize=5)
        ax.set_title(title, fontsize=6)
    for ax in axes.flat:
        ax.tick_params(labelsize=5)
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "fig1_eda_overview.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Kaydedildi: outputs/figures/fig1_eda_overview.png")

    # ---- Fig. 2: sadeleştirilmiş korelasyon ısı haritası (10 sütun, değerler yazılı) ----
    cols = ["Age", "TotalWorkingYears", "YearsAtCompany", "CareerTenure",
            "YearsInCurrentRole", "YearsWithCurrManager", "JobLevel",
            "MonthlyIncome", "CompensationEstimate", "SurveyScore"]
    corr = df[cols].corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    fig, ax = plt.subplots(figsize=(3.5, 3.0))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", annot_kws={"size": 4.5},
                cmap="RdBu_r", vmin=-1, vmax=1, center=0, cbar=False,
                linewidths=0.3, ax=ax)
    ax.tick_params(labelsize=5)
    fig.tight_layout()
    fig.savefig(config.FIG_DIR / "fig2_corr_compact.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Kaydedildi: outputs/figures/fig2_corr_compact.png")

if __name__ == "__main__":
    df = load()
    step1_overview(df)

    all_cols = COLS_ID_CONST + COLS_BINARY + COLS_NOMINAL + COLS_ORDINAL + COLS_NUMERIC + [TARGET_COL]
    print("\nSınıflandırılan sütun sayısı:", len(all_cols), "/", df.shape[1])
    print("Eksik kalan :", set(df.columns) - set(all_cols))
    print("Fazla/yanlış:", set(all_cols) - set(df.columns))
    step2_class_distribution(df)
    step3a_missing(df)
    step3b_duplicates(df)
    step3c_outliers(df)
    step3d_logic_and_summary(df)
    step4a_correlation(df)
    step4b_categorical(df)
    step4c_numeric(df)
    step5_report_figures(df)