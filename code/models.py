"""Ü3 - Classification (Ertuğrul)

Beş sınıflandırıcıyı aynı koşullarda kurar, hiperparametrelerini yalnızca eğitim verisinde
5-fold stratified CV ile ayarlar ve dengeleme stratejilerini karşılaştırır. Test verisine dokunmaz.

Kullanım (code/ klasöründe):
    python models.py                      # hepsini ayarlar, tabloları/figürü/modelleri kaydeder

Adnan (Ü4) için:
    from models import load_best_models
    models = load_best_models()           # {"DecisionTree": fitted_pipeline, ...}, her modelin seçilen dengelemesiyle
    # Pipeline ham X_test alır: ön işleme (prep) pipeline'ın içinde, yeniden fit gerekmez.

Çıktılar:
    outputs/tables/t3_cv_results.csv      model × dengeleme: en iyi parametreler, CV ort ± std, train-CV farkı
    outputs/tables/t3_cv_folds.csv        seçilen yapılandırmaların fold bazında skorları
    outputs/figures/f5_tree.png           seçilen karar ağacının ilk 3 seviyesi
    outputs/models/<Model>_<dengeleme>.joblib + best_models.json   (git'e eklenmez, kodla yeniden üretilir)

D3, D5, D6, D7 gibi kodlar PROJE_GUNLUGU.md içindeki Karar Kaydı'na aittir.
"""
import json
import time

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import make_scorer, precision_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, plot_tree

from config import CV_FOLDS, FIG_DIR, MODEL_DIR, RANDOM_STATE, TABLE_DIR
from preprocessing import build_preprocessor, clean, load_raw, split

# Ana metrik F1 (Yes sınıfı), diğerleri de kaydedilir (D6). Model seçimi (refit) F1'e göre.
SCORING = {
    "f1": "f1",
    "recall": "recall",
    "precision": make_scorer(precision_score, zero_division=0),   # hiç "Yes" tahmini yoksa uyarı yerine 0
    "roc_auc": "roc_auc",
    "pr_auc": "average_precision",
    "balanced_acc": "balanced_accuracy",
}
REFIT = "f1"

BALANCINGS = ["none", "class_weight", "smote"]
CLASS_WEIGHT_MODELS = {"DecisionTree", "RandomForest", "LogisticRegression"}   # NB ve KNN'de class_weight yok


def get_model_specs():
    """{ad: (estimator, param_grid, scale)}. Izgaralar bilerek küçük: 1176 kişilik veride hepsi birkaç dakikada biter.

    scale: ön işlemede StandardScaler uygulanıp uygulanmayacağı.
      - Ağaçlar ölçekten etkilenmez → False
      - KNN (mesafe) ve LR (düzenlileştirme) ölçeğe duyarlı → True
      - GaussianNB → True: var_smoothing, en büyük varyansla (maaş ≈ 2e7) çarpılır. Ölçeksiz veride
        bu ekleme 0/1 sütunların varyansını (≈0.25) bastırır ve o sütunların bilgisi kaybolur.
    """
    rs = RANDOM_STATE
    return {
        # Yorumlanabilir, kural üretir; derinlik ve yaprak büyüklüğü aşırı öğrenmeyi sınırlar
        "DecisionTree": (
            DecisionTreeClassifier(random_state=rs),
            {"max_depth": [3, 5, 7, 10, None], "min_samples_leaf": [1, 5, 10, 20],
             "criterion": ["gini", "entropy"]},
            False,
        ),
        # Ensemble: birçok ağacın ortalaması DT'nin varyansını azaltır
        "RandomForest": (
            RandomForestClassifier(n_estimators=300, random_state=rs, n_jobs=1),
            {"max_depth": [None, 10], "min_samples_leaf": [1, 3, 5], "max_features": ["sqrt", 0.5]},
            False,
        ),
        # Olasılıksal, hızlı baseline; özelliklerin bağımsız olduğunu varsayar
        "NaiveBayes": (
            GaussianNB(),
            {"var_smoothing": [1e-9, 1e-7, 1e-5, 1e-3, 1e-2, 1e-1, 0.3, 1.0]},
            True,
        ),
        # Mesafeye dayalı; one-hot ile 48 boyutta zorlanması beklenir
        "KNN": (
            KNeighborsClassifier(),
            {"n_neighbors": [3, 5, 7, 11, 15, 21, 31], "weights": ["uniform", "distance"], "p": [1, 2]},
            True,
        ),
        # Doğrusal referans model; ön denemede en iyi PR-AUC (t_feature_ablation.csv)
        # alpha = 1/C düzenlileştirme gücü (sklearn 1.10'da C kullanımdan kalktı; büyük alpha = güçlü düzenlileştirme)
        "LogisticRegression": (
            LogisticRegression(max_iter=5000),
            {"alpha": [1000, 100, 10, 1, 0.1, 0.01]},
            True,
        ),
    }


def build_pipeline(estimator, balancing="none", scale=True):
    """prep → (SMOTE) → model. imblearn Pipeline'ı, SMOTE'u yalnızca eğitim fold'larına uygular (D5).

    balancing: "none" | "class_weight" (hatalar sınıf oranının tersiyle ağırlıklanır) | "smote"
    """
    clf = clone(estimator)
    steps = [("prep", build_preprocessor(scale=scale))]
    if balancing == "class_weight":
        clf.set_params(class_weight="balanced")
    elif balancing == "smote":
        steps.append(("smote", SMOTE(random_state=RANDOM_STATE)))
    elif balancing != "none":
        raise ValueError(f"Bilinmeyen dengeleme: {balancing}")
    steps.append(("clf", clf))
    return Pipeline(steps)


def _cv():
    return StratifiedKFold(n_splits=CV_FOLDS, shuffle=True, random_state=RANDOM_STATE)   # D7


def _tune_one(name, balancing, X, y):
    """Tek model × dengeleme için GridSearchCV. (fitted best pipeline, özet satırı, fold skorları) döndürür."""
    estimator, grid, scale = get_model_specs()[name]
    search = GridSearchCV(
        build_pipeline(estimator, balancing, scale),
        {f"clf__{k}": v for k, v in grid.items()},
        scoring=SCORING, refit=REFIT, cv=_cv(), n_jobs=-1, return_train_score=True,
    )
    start = time.perf_counter()
    search.fit(X, y)
    res, i = search.cv_results_, search.best_index_

    row = {"Model": name, "Balancing": balancing,
           "Best_params": json.dumps({k.removeprefix("clf__"): v for k, v in search.best_params_.items()}),
           "N_configs": len(res["params"])}
    for m in SCORING:
        row[f"CV_{m}_mean"] = res[f"mean_test_{m}"][i]
        row[f"CV_{m}_std"] = res[f"std_test_{m}"][i]
    row["Train_f1_mean"] = res["mean_train_f1"][i]
    row["Gap_f1"] = row["Train_f1_mean"] - row["CV_f1_mean"]       # aşırı öğrenme göstergesi
    row["Time_s"] = time.perf_counter() - start

    folds = pd.DataFrame({m: [res[f"split{k}_test_{m}"][i] for k in range(CV_FOLDS)] for m in SCORING})
    folds.insert(0, "Fold", range(1, CV_FOLDS + 1))
    folds.insert(0, "Balancing", balancing)
    folds.insert(0, "Model", name)
    return search.best_estimator_, row, folds


def tune_all(X_train, y_train, balancings=BALANCINGS):
    """Bütün model × dengeleme kombinasyonlarını ayarlar.

    Döndürür:
      models : {"Model|dengeleme": fitted_best_pipeline}
      cv_df  : her kombinasyon için bir satır; "Selected" = o modelin CV F1'i en yüksek dengelemesi
      folds  : seçilen kombinasyonların fold skorları (Adnan, test sonucunun yanına ort ± std yazmak için)
    """
    models, rows, fold_tables = {}, [], []
    for name in get_model_specs():
        for bal in balancings:
            if bal == "class_weight" and name not in CLASS_WEIGHT_MODELS:
                continue
            model, row, folds = _tune_one(name, bal, X_train, y_train)
            models[f"{name}|{bal}"] = model
            rows.append(row)
            fold_tables.append(folds)
            print(f"  {name:<19} {bal:<13} CV F1 {row['CV_f1_mean']:.3f} ± {row['CV_f1_std']:.3f}  "
                  f"PR-AUC {row['CV_pr_auc_mean']:.3f}  train F1 {row['Train_f1_mean']:.3f}  ({row['Time_s']:.0f} sn)")

    cv_df = pd.DataFrame(rows)
    best_idx = cv_df.groupby("Model", sort=False)["CV_f1_mean"].idxmax()
    cv_df["Selected"] = cv_df.index.isin(best_idx)

    selected = set(zip(cv_df.loc[best_idx, "Model"], cv_df.loc[best_idx, "Balancing"]))
    folds = pd.concat(fold_tables, ignore_index=True)
    folds = folds[[(m, b) in selected for m, b in zip(folds["Model"], folds["Balancing"])]].reset_index(drop=True)
    return models, cv_df, folds


def save_models(models, cv_df):
    """Her pipeline'ı .joblib olarak, seçilenlerin listesini best_models.json olarak kaydeder."""
    for key, model in models.items():
        joblib.dump(model, MODEL_DIR / f"{key.replace('|', '_')}.joblib")
    best = {r.Model: f"{r.Model}_{r.Balancing}.joblib" for r in cv_df[cv_df["Selected"]].itertuples()}
    (MODEL_DIR / "best_models.json").write_text(json.dumps(best, indent=2))


def load_best_models():
    """Her model türü için seçilen (CV F1'i en yüksek) dengelemenin fitted pipeline'ı: {ad: pipeline}.

    Önce `python models.py` çalıştırılmış olmalı. Model dosyaları sklearn sürümüne bağlıdır;
    başka bilgisayarda hata verirse models.py'yi orada yeniden çalıştırın.
    """
    best = json.loads((MODEL_DIR / "best_models.json").read_text())
    return {name: joblib.load(MODEL_DIR / file) for name, file in best.items()}


def plot_selected_tree(pipeline, path, depth=3):
    """Seçilen karar ağacının ilk `depth` seviyesi (rapora yer kalırsa).

    class_weight="balanced" ile eğitildiyse "value" oranları ağırlıklıdır: kökte [0.5, 0.5] görünür.
    """
    names = pipeline.named_steps["prep"].get_feature_names_out()
    fig, ax = plt.subplots(figsize=(7.16, 3.2))        # IEEE çift sütun genişliği
    plot_tree(pipeline.named_steps["clf"], max_depth=depth, feature_names=names, class_names=["Stay", "Leave"],
              filled=True, impurity=False, proportion=True, rounded=True, label="root", precision=2,
              fontsize=5, ax=ax)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    X_train, X_test, y_train, y_test = split(clean(load_raw()))   # X_test burada KULLANILMAZ
    print(f"Eğitim: {len(y_train)} kişi, {y_train.sum()} ayrılan · {CV_FOLDS}-fold stratified CV · refit = {REFIT}\n")

    models, cv_df, folds = tune_all(X_train, y_train)

    cv_df.round(4).to_csv(TABLE_DIR / "t3_cv_results.csv", index=False)
    folds.round(4).to_csv(TABLE_DIR / "t3_cv_folds.csv", index=False)
    save_models(models, cv_df)

    dt_bal = cv_df.loc[cv_df["Selected"] & (cv_df["Model"] == "DecisionTree"), "Balancing"].item()
    plot_selected_tree(models[f"DecisionTree|{dt_bal}"], FIG_DIR / "f5_tree.png")

    sel = cv_df[cv_df["Selected"]].sort_values("CV_f1_mean", ascending=False)
    print("\nSeçilen yapılandırmalar (CV F1'e göre sıralı):")
    for r in sel.itertuples():
        print(f"  {r.Model:<19} {r.Balancing:<13} F1 {r.CV_f1_mean:.3f}±{r.CV_f1_std:.3f}  "
              f"Recall {r.CV_recall_mean:.3f}  Precision {r.CV_precision_mean:.3f}  "
              f"ROC-AUC {r.CV_roc_auc_mean:.3f}  PR-AUC {r.CV_pr_auc_mean:.3f}  train-CV farkı {r.Gap_f1:+.3f}")
        print(f"  {'':<19} {r.Best_params}")
    print(f"\nKaydedildi: t3_cv_results.csv, t3_cv_folds.csv, f5_tree.png, {len(models)} model + best_models.json")
