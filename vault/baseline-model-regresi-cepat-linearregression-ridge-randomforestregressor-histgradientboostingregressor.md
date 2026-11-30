---
id: baseline-model-regresi-cepat-linearregression-ridge-randomforestregressor-histgradientboostingregressor
title: Quick Regression Baseline Models (LinearRegression, Ridge, RandomForest, HistGradientBoosting)
subtitle: Membuat model baseline regresi secara cepat menggunakan LinearRegression, Ridge, RandomForestRegressor, atau HistGradientBoostingRegressor.
type: helper
category: modeling-baseline
stack: [python, scikit-learn]
tags:
  [modeling, baseline, regression, ridge, random-forest, hist-gradient-boosting]
assumptions:
  - "Use-case: Dipakai saat memulai pemodelan prediksi angka kontinu untuk memperoleh benchmark awal secara cepat dan terstandar."
  - "Apa: Fungsi ini mengembalikan objek estimator regresi scikit-learn sesuai pilihan ('linear', 'ridge', 'rf', atau 'hgb')."
  - "Kenapa: Membandingkan model linear sederhana (LinearRegression atau Ridge) dengan model non-linear berbasis pohon (RandomForest atau HistGradientBoosting) membantu melihat apakah hubungan fitur ke target cenderung linear atau kompleks."
  - "Bagaimana: Panggil get_regression_baseline(model_name, random_state), latih dengan .fit(X_train, y_train), lalu hasilkan prediksi angka kontinu lewat .predict(X_val)."
notes: Ridge memakai regularisasi L2 sehingga lebih stabil dibanding LinearRegression biasa ketika fitur numerik saling berkorelasi.
---

```python
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor  # Mengimpor model regresi berbasis pohon dari scikit-learn
from sklearn.linear_model import LinearRegression, Ridge  # Mengimpor model regresi linear biasa dan Ridge


def get_regression_baseline(model_name: str = "ridge", random_state: int = 42):  # Mendefinisikan fungsi pembuat model baseline regresi
    name = model_name.lower().strip()  # Menormalkan nama model menjadi huruf kecil tanpa spasi
    if name in {"linear", "linreg"}:  # Jika memilih regresi linear standar tanpa regularisasi
        return LinearRegression()  # Mengembalikan instance LinearRegression
    if name == "ridge":  # Jika memilih Ridge regression dengan regularisasi L2
        return Ridge(alpha=1.0, random_state=random_state)  # Mengembalikan instance Ridge dengan parameter alpha=1.0
    if name in {"rf", "random_forest"}:  # Jika memilih RandomForestRegressor
        return RandomForestRegressor(n_estimators=200, n_jobs=-1, random_state=random_state)  # Mengembalikan RandomForestRegressor dengan 200 pohon
    if name in {"hgb", "hist_gb", "histgradientboosting"}:  # Jika memilih HistGradientBoostingRegressor
        return HistGradientBoostingRegressor(random_state=random_state)  # Mengembalikan HistGradientBoostingRegressor siap latih
    raise ValueError(f"Model baseline regresi tidak dikenal: '{model_name}'")  # Melempar error jika nama model tidak dikenali
```
