"""Ü2 - Data Preprocessing (Affan)

Kullanım:
    from preprocessing import load_raw, clean, split, build_preprocessor
    X_train, X_test, y_train, y_test = split(clean(load_raw()))
    prep = build_preprocessor(scale=True)    # KNN, LR: True / ağaç modelleri: False
    # prep burada fit edilmez; modelle aynı Pipeline'a konur, CV içinde fit edilir

"Temizlik olmasaydı" karşılaştırması (ablation, Ü4) için:
    X_train, X_test, y_train, y_test = split(clean_minimal(load_raw()))   # aynı kişiler, aynı bölme
    prep = build_basic_preprocessor(scale=True)

Kontrol çıktısı için (code/ klasöründe): python preprocessing.py
D4, D8 gibi kodlar PROJE_GUNLUGU.md içindeki Karar Kaydı'na aittir.
"""
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted

from config import DATA_PATH, RANDOM_STATE, TARGET, TEST_SIZE

# Silinecek sütunlar ve gerekçeleri (D8, D9)
DROP_CONSTANT = ["EmployeeCount", "Over18", "StandardHours"]   # herkeste aynı değer
DROP_ID = ["EmployeeNumber"]                                   # yalnızca kimlik numarası
DROP_DERIVED = ["CompensationEstimate", "CareerTenure"]        # MonthlyIncome ve YearsAtCompany'den türetilmiş
DROP_NOISE = ["DepartmentGroup", "SurveyScore"]                # hedefle ilişkisiz, anlamı belirsiz
DROP_COLS = DROP_CONSTANT + DROP_ID + DROP_DERIVED + DROP_NOISE

# Geçerli üst sınırlar (D10). Veriden hesaplanmaz, sabit kuraldır.
MAX_VALID = {"MonthlyIncome": 19999, "DistanceFromHome": 29}

TRAVEL_ORDER = {"Non-Travel": 0, "Travel_Rarely": 1, "Travel_Frequently": 2}   # D13
TARGET_MAP = {"No": 0, "Yes": 1}

# clean() sonrası kalan 30 özelliğin türleri (D12)
FEATURES_NUM = ["Age", "DailyRate", "DistanceFromHome", "HourlyRate", "MonthlyIncome", "MonthlyRate",
                "NumCompaniesWorked", "PercentSalaryHike", "TotalWorkingYears", "TrainingTimesLastYear",
                "YearsAtCompany", "YearsInCurrentRole", "YearsSinceLastPromotion", "YearsWithCurrManager"]
FEATURES_ORD = ["BusinessTravel", "Education", "EnvironmentSatisfaction", "JobInvolvement", "JobLevel",
                "JobSatisfaction", "RelationshipSatisfaction", "StockOptionLevel", "WorkLifeBalance"]
FEATURES_BIN = {"Gender": ["Female", "Male"], "OverTime": ["No", "Yes"], "PerformanceRating": [3, 4]}   # ilki 0, ikincisi 1
FEATURES_CAT = ["Department", "EducationField", "JobRole", "MaritalStatus"]


def load_raw(path=DATA_PATH):
    """CSV'yi okur, hiçbir şey silmez. JobRole'deki "<undefined>" eksik değer sayılır (D15)."""
    return pd.read_csv(path, na_values=["<undefined>"])


def clean(df):
    """Split'ten önce uygulanan sabit kurallar.

    Veriden istatistik öğrenmez ve eksikleri doldurmaz. Doldurma, yalnızca eğitim
    verisine fit edilecek pipeline'da yapılır (D5).
    """
    # Kopyalar sütunlardan önce silinir: EmployeeNumber dururken yalnızca gerçek kopyalar eşleşir (D4)
    df = df.drop_duplicates().drop(columns=DROP_COLS)

    # Aralık dışı değerler: satır kalır, yalnızca şüpheli değer eksik sayılır (D10)
    for col, upper in MAX_VALID.items():
        df[col] = df[col].mask(df[col] > upper)

    df["BusinessTravel"] = df["BusinessTravel"].map(TRAVEL_ORDER)
    df[TARGET] = df[TARGET].map(TARGET_MAP)
    return df


def clean_minimal(df):
    """Ablation için: yalnızca kopyaları siler ve hedefi 0/1 yapar, başka hiçbir şeye dokunmaz.

    Kopyalar burada da silinir. Yoksa aynı kişi hem eğitime hem teste düşer ve test seti
    clean() ile aynı kişilerden oluşmaz, yani karşılaştırma adil olmaz.
    """
    df = df.drop_duplicates()
    return df.assign(**{TARGET: df[TARGET].map(TARGET_MAP)})


def split(df):
    """Temiz veriyi sınıf oranını koruyarak böler (D7): X_train, X_test, y_train, y_test."""
    X = df.drop(columns=TARGET)
    y = df[TARGET]
    return train_test_split(X, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE)


class GroupMedianImputer(TransformerMixin, BaseEstimator):
    """Bir sütunun eksiklerini, kişinin grubundaki medyanla doldurur.

    Girdi iki sütunlu DataFrame'dir: [doldurulacak sütun, grup sütunu]. Çıktı yalnızca
    doldurulan sütundur. Eğitimde görülmeyen grup için genel medyan kullanılır.
    """

    def fit(self, X, y=None):
        value, group = X.columns
        self.value_name_ = value
        self.medians_ = X.groupby(group)[value].median()
        self.overall_median_ = X[value].median()
        return self

    def transform(self, X):
        check_is_fitted(self)
        value, group = X.columns
        fill = X[group].map(self.medians_).fillna(self.overall_median_)
        return X[[value]].fillna({value: fill})

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self)
        return [self.value_name_]


def build_preprocessor(scale=True):
    """Doldurma + encoding (+ ölçekleme). Fit edilmemiş ColumnTransformer döndürür (D5).

    scale=True : sayısal ve sıralı sütunlara StandardScaler (KNN, LR)
    scale=False: ölçekleme yok (Decision Tree, Random Forest)
    """
    def scaled(imputer):
        return Pipeline([("impute", imputer), ("scale", StandardScaler() if scale else "passthrough")])

    other_num = [c for c in FEATURES_NUM if c != "MonthlyIncome"]
    return ColumnTransformer([
        # Maaşı büyük ölçüde iş seviyesi belirliyor, bu yüzden seviye medyanı
        ("income", scaled(GroupMedianImputer()), ["MonthlyIncome", "JobLevel"]),
        ("num", scaled(SimpleImputer(strategy="median")), other_num),
        ("ord", scaled(SimpleImputer(strategy="most_frequent")), FEATURES_ORD),
        ("bin", OrdinalEncoder(categories=list(FEATURES_BIN.values())), list(FEATURES_BIN)),
        # Eksik iş rolü tahmin edilmez, "Unknown" ayrı bir kategori olur
        ("cat", Pipeline([
            ("impute", SimpleImputer(strategy="constant", fill_value="Unknown")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]), FEATURES_CAT),
    ], verbose_feature_names_out=False)


def build_basic_preprocessor(scale=True):
    """clean_minimal() verisi için, modellerin çalışmasına yetecek en basit hazırlık.

    Sayılara genel medyan, metinlere en sık değer + one-hot. Sütunlara özel karar içermez.
    """
    return ColumnTransformer([
        ("num", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler() if scale else "passthrough"),
        ]), make_column_selector(dtype_include="number")),
        ("cat", Pipeline([
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]), make_column_selector(dtype_exclude="number")),
    ], verbose_feature_names_out=False)


if __name__ == "__main__":
    raw = load_raw()
    df = clean(raw)
    X_train, X_test, y_train, y_test = split(df)

    print(f"Ham veri     : {raw.shape[0]} satır, {raw.shape[1]} sütun")
    print(f"Temiz veri   : {df.shape[0]} satır, {df.shape[1]} sütun ({df.shape[1] - 1} özellik + hedef)")
    print(f"Silinen      : {raw.duplicated().sum()} kopya satır, {len(DROP_COLS)} sütun ({', '.join(DROP_COLS)})")
    for name, y in [("Eğitim", y_train), ("Test", y_test)]:
        print(f"{name:<13}: {len(y)} kişi, {y.sum()} ayrılan (%{100 * y.mean():.1f})")
    print("\nEksik değerler (doldurma pipeline'da yapılacak):")
    missing = df.isna().sum()
    print(missing[missing > 0].to_string())

    prep = build_preprocessor().fit(X_train)   # yalnızca eğitim verisi
    for name, X in [("Eğitim", X_train), ("Test", X_test)]:
        out = pd.DataFrame(prep.transform(X), columns=prep.get_feature_names_out())
        print(f"\n{name} (pipeline sonrası): {out.shape[0]} satır, {out.shape[1]} sütun, {out.isna().sum().sum()} eksik")

    M_train, M_test, _, _ = split(clean_minimal(raw))
    same = M_train.index.equals(X_train.index) and M_test.index.equals(X_test.index)
    basic = build_basic_preprocessor().fit(M_train)
    print(f"\nclean_minimal: {M_train.shape[1]} özellik, pipeline sonrası {basic.transform(M_test).shape[1]} sütun, "
          f"clean() ile aynı bölme: {'evet' if same else 'HAYIR'}")
