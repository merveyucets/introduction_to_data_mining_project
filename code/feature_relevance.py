"""Ü2 - Feature relevance (Affan)

Hangi özellik ayrılmayı tahmin etmeye yarıyor, zayıf olanları silmek modele bir şey kazandırıyor mu?
Yalnızca eğitim verisi kullanılır, test verisine bakılmaz.

Çalıştırma (code/ klasöründe): python feature_relevance.py
Çıktılar: outputs/tables/t_feature_relevance.csv, outputs/tables/t_feature_ablation.csv,
          outputs/figures/f_feature_relevance.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import mutual_info_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_validate
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder
from sklearn.tree import DecisionTreeClassifier

from config import CV_FOLDS, FIG_DIR, RANDOM_STATE, TABLE_DIR
from preprocessing import (DROP_NOISE, FEATURES_BIN, FEATURES_CAT, FEATURES_NUM, FEATURES_ORD,
                           build_preprocessor, clean, load_raw, split)

N_SHUFFLES = 100    # şans sınırı için hedefin kaç kez karıştırılacağı
N_MI_RUNS = 20      # MI tahmini rastgelelik içerir, bu kadar çalıştırmanın ortalaması alınır
ALPHA = 0.05


def relevance_table(X, y, noise):
    """Her özellik için MI, şans sınırı ve p-değeri.

    Şans sınırı: hedef rastgele karıştırıldığında özelliğin aldığı MI puanlarının %95'lik değeri.
    noise: silinen DepartmentGroup ve SurveyScore, silme kararını sınamak için tabloya eklenir.
    """
    # MI boş hücre kabul etmez, bu yüzden pipeline'daki doldurma kuralları kullanılır
    prep = build_preprocessor(scale=False).fit(X)
    filled = pd.DataFrame(prep.transform(X), columns=prep.get_feature_names_out(), index=X.index)
    data = filled[FEATURES_NUM + FEATURES_ORD].astype(float)
    categories = X[list(FEATURES_BIN) + FEATURES_CAT].fillna("Unknown").join(noise["DepartmentGroup"])
    data = data.join(categories.apply(lambda s: s.astype("category").cat.codes)).join(noise["SurveyScore"])

    continuous = FEATURES_NUM + ["SurveyScore"]
    discrete = np.array([c not in continuous for c in data.columns])

    def mi(target, seed):
        return mutual_info_classif(data, target, discrete_features=discrete, random_state=seed)

    rng = np.random.default_rng(RANDOM_STATE)
    score = np.mean([mi(y, seed) for seed in range(N_MI_RUNS)], axis=0)
    by_chance = [mi(rng.permutation(y), seed) for seed in range(N_SHUFFLES)]

    def p_value(col):
        if col in categories:
            return chi2_contingency(pd.crosstab(categories[col], y)).pvalue
        values = noise[col] if col in noise else X[col]      # doldurulmamış gerçek değerler
        return mannwhitneyu(values[y == 1].dropna(), values[y == 0].dropna()).pvalue

    table = pd.DataFrame({
        "Feature": data.columns,
        "MI": score,
        "Chance_level_95": np.quantile(by_chance, 0.95, axis=0),
        "Test": ["chi-square" if c in categories else "Mann-Whitney" for c in data.columns],
        "p_value": [p_value(c) for c in data.columns],
    })
    weak = (table["MI"] <= table["Chance_level_95"]) & (table["p_value"] > ALPHA)
    table["Result"] = np.where(weak, "weak", "relevant")
    table["Decision"] = np.where(table["Feature"].isin(DROP_NOISE), "dropped", "kept")
    return table.sort_values("MI", ascending=False, ignore_index=True)


def preprocessor_without(drop, scale):
    """build_preprocessor() ile aynı adımlar, yalnızca verilen sütunlar çıkarılmış."""
    prep = build_preprocessor(scale)
    steps = []
    for name, step, cols in prep.transformers:
        cols = [c for c in cols if c not in drop]
        if name == "bin":
            step = OrdinalEncoder(categories=[FEATURES_BIN[c] for c in cols])
        steps.append((name, step, cols))
    return prep.set_params(transformers=steps)


def ablation_table(X, y, weak):
    """Beş modelde tüm özellikler ile zayıflar silinmiş hâlin çapraz doğrulama karşılaştırması.

    Amaç model seçmek değildir, bu yüzden hiperparametre ayarı yapılmaz (o iş models.py'de).
    """
    models = {   # ad: (model, ölçekleme gerekli mi)
        "Decision Tree": (DecisionTreeClassifier(max_depth=5, class_weight="balanced", random_state=RANDOM_STATE), False),
        "Random Forest": (RandomForestClassifier(300, min_samples_leaf=3, class_weight="balanced",
                                                 random_state=RANDOM_STATE), False),
        "Naive Bayes": (GaussianNB(), False),
        "KNN": (KNeighborsClassifier(), True),
        "Logistic Regression": (LogisticRegression(max_iter=2000, class_weight="balanced"), True),
    }
    cv = RepeatedStratifiedKFold(n_splits=CV_FOLDS, n_repeats=3, random_state=RANDOM_STATE)
    rows = []
    for name, (model, scale) in models.items():
        for label, drop in [("all", []), ("without weak", weak)]:
            pipe = Pipeline([("prep", preprocessor_without(drop, scale)), ("clf", model)])
            res = cross_validate(pipe, X, y, cv=cv, n_jobs=4, scoring={"f1": "f1", "pr": "average_precision"})
            rows.append({"Model": name, "Features": label, "N_features": X.shape[1] - len(drop),
                         "F1_mean": res["test_f1"].mean(), "F1_std": res["test_f1"].std(),
                         "PR_AUC_mean": res["test_pr"].mean(), "PR_AUC_std": res["test_pr"].std()})
    return pd.DataFrame(rows)


def plot_relevance(table, path):
    t = table.iloc[::-1].reset_index(drop=True)       # en yüksek puan en üstte
    above = t["MI"] > t["Chance_level_95"]
    labels = [f"{f} (dropped)" if d == "dropped" else f for f, d in zip(t["Feature"], t["Decision"])]

    fig, ax = plt.subplots(figsize=(3.5, 4.8))
    ax.barh(t.index[above], t["MI"][above], height=0.62, color="#4C72B0", label="Above chance level")
    ax.barh(t.index[~above], t["MI"][~above], height=0.62, color="#B8B8B8", label="Not above chance level")
    ax.vlines(t["Chance_level_95"], t.index - 0.42, t.index + 0.42, color="#222222", lw=1.1,
              label="Chance level (95%)")
    ax.set_yticks(t.index, labels, fontsize=5.5)
    ax.set_ylim(-0.7, len(t) - 0.3)
    ax.set_xlim(left=0)
    ax.tick_params(axis="x", labelsize=6)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Mutual information with Attrition (training set)", fontsize=6.5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=5.5, frameon=False, loc="center right", bbox_to_anchor=(1.0, 0.6))
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    raw = load_raw()
    X_train, _, y_train, _ = split(clean(raw))
    noise = raw.loc[X_train.index, DROP_NOISE]

    relevance = relevance_table(X_train, y_train, noise)
    relevance.round(4).to_csv(TABLE_DIR / "t_feature_relevance.csv", index=False)
    plot_relevance(relevance, FIG_DIR / "f_feature_relevance.png")
    print(relevance.round(4).to_string(index=False))

    weak = relevance.query("Result == 'weak' and Decision == 'kept'")["Feature"].tolist()
    print(f"\nZayıf özellikler ({len(weak)}): {', '.join(weak)}\n")

    ablation = ablation_table(X_train, y_train, weak)
    ablation.round(3).to_csv(TABLE_DIR / "t_feature_ablation.csv", index=False)
    print(ablation.round(3).to_string(index=False))
