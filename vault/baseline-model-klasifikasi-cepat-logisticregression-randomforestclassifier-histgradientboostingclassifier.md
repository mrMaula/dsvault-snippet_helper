---
id: baseline-model-klasifikasi-cepat-logisticregression-randomforestclassifier-histgradientboostingclassifier
title: Quick Classification Baseline Models (LogisticRegression, RandomForest, HistGradientBoosting)
subtitle: Membuat model baseline klasifikasi secara cepat menggunakan LogisticRegression, RandomForestClassifier, atau HistGradientBoostingClassifier.
type: helper
category: modeling-baseline
stack: [python, scikit-learn]
tags:
  [
    modeling,
    baseline,
    classification,
    logistic-regression,
    random-forest,
    hist-gradient-boosting,
  ]
assumptions:
  - "Use-case: Dipakai di awal tahap pemodelan untuk mendapatkan model acuan pertama yang cepat sebelum mencoba arsitektur kompleks atau tuning mendalam."
  - "Apa: Fungsi ini membuat dan mengembalikan estimator klasifikasi scikit-learn sesuai pilihan model ('logreg', 'rf', atau 'hgb') dengan random_state yang konsisten."
  - "Kenapa: Memiliki baseline yang cepat dan sederhana membantu memastikan pipeline data berjalan tanpa error serta memberi patokan skor minimum yang harus dilewati model berikutnya."
  - "Bagaimana: Pilih model ('logreg', 'rf', atau 'hgb'), atur random_state (default 42), panggil .fit(X_train, y_train), lalu gunakan .predict(X_val) atau .predict_proba(X_val)."
notes: HistGradientBoostingClassifier secara bawaan mendukung nilai NaN pada fitur numerik dan cocok untuk dataset tabular berukuran menengah hingga besar.
---

```python
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier  # Mengimpor model ensemble berbasis pohon dari scikit-learn
from sklearn.linear_model import LogisticRegression  # Mengimpor model klasifikasi linear LogisticRegression


def get_classification_baseline(model_name: str = "logreg", random_state: int = 42):  # Mendefinisikan fungsi pembuat model baseline klasifikasi
    name = model_name.lower().strip()  # Menormalkan nama model menjadi huruf kecil tanpa spasi tepi
    if name in {"logreg", "logistic"}:  # Jika memilih LogisticRegression sebagai baseline linear cepat
        return LogisticRegression(max_iter=1000, random_state=random_state)  # Mengembalikan model LogisticRegression dengan batas iterasi 1000
    if name in {"rf", "random_forest"}:  # Jika memilih RandomForestClassifier berbasis banyak decision tree
        return RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=random_state)  # Mengembalikan RandomForest dengan 200 pohon dan seluruh core CPU
    if name in {"hgb", "hist_gb", "histgradientboosting"}:  # Jika memilih HistGradientBoostingClassifier berbasis histogram boosting
        return HistGradientBoostingClassifier(random_state=random_state)  # Mengembalikan model HistGradientBoostingClassifier siap latih
    raise ValueError(f"Model baseline klasifikasi tidak dikenal: '{model_name}'")  # Melempar error jika nama model di luar pilihan yang tersedia
```
