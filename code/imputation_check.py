"""Ü2 - Doldurma yöntemlerinin karşılaştırması (Affan)

Değeri bilinen kişilerin maaşı ve iş rolü gizlenir, yöntemlerin gerçeğe ne kadar yaklaştığı ölçülür.
build_preprocessor() içindeki doldurma kararlarının kanıtıdır. Yalnızca eğitim verisi kullanılır.

Çalıştırma (code/ klasöründe): python imputation_check.py
Çıktı: outputs/tables/t_imputation_check.csv
"""
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold

from config import CV_FOLDS, RANDOM_STATE, TABLE_DIR
from preprocessing import GroupMedianImputer, clean, load_raw, split


def income_errors(X):
    """Maaş: genel medyan ile iş seviyesi medyanının ortalama mutlak hatası."""
    known = X[X["MonthlyIncome"].notna()]
    errors = {"overall median": [], "median by JobLevel": []}
    for fit_idx, hide_idx in KFold(CV_FOLDS, shuffle=True, random_state=RANDOM_STATE).split(known):
        fit, hidden = known.iloc[fit_idx], known.iloc[hide_idx]
        true = hidden["MonthlyIncome"]
        cols = ["MonthlyIncome", "JobLevel"]
        by_level = GroupMedianImputer().fit(fit[cols]).transform(hidden[cols].assign(MonthlyIncome=float("nan")))
        errors["overall median"].append((true - fit["MonthlyIncome"].median()).abs())
        errors["median by JobLevel"].append((true - by_level["MonthlyIncome"]).abs())
    return {method: pd.concat(e).mean() for method, e in errors.items()}, len(known)


def role_accuracy(X):
    """İş rolü: en sık değerle tahminin doğruluk oranı (genel ve Department + JobLevel içinde)."""
    known = X[X["JobRole"].notna()]
    hits = {"overall mode": [], "mode by Department + JobLevel": []}
    cv = StratifiedKFold(CV_FOLDS, shuffle=True, random_state=RANDOM_STATE)
    for fit_idx, hide_idx in cv.split(known, known["JobRole"]):
        fit, hidden = known.iloc[fit_idx], known.iloc[hide_idx]
        overall = fit["JobRole"].mode()[0]
        groups = ["Department", "JobLevel"]
        modes = fit.groupby(groups)["JobRole"].agg(lambda s: s.mode()[0]).rename("guess")
        guess = hidden.join(modes, on=groups)["guess"].fillna(overall)
        hits["overall mode"].append(hidden["JobRole"] == overall)
        hits["mode by Department + JobLevel"].append(hidden["JobRole"] == guess)
    return {method: pd.concat(h).mean() for method, h in hits.items()}, len(known)


if __name__ == "__main__":
    X_train, _, _, _ = split(clean(load_raw()))
    rows = []
    for col, metric, (scores, n) in [("MonthlyIncome", "mean absolute error", income_errors(X_train)),
                                     ("JobRole", "accuracy", role_accuracy(X_train))]:
        rows += [{"Attribute": col, "Method": m, "Metric": metric, "Value": round(v, 3), "N_known": n}
                 for m, v in scores.items()]
    table = pd.DataFrame(rows)
    table.to_csv(TABLE_DIR / "t_imputation_check.csv", index=False)
    print(table.to_string(index=False))
