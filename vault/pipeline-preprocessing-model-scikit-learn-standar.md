---
id: pipeline-preprocessing-model-scikit-learn-standar
title: Standard Scikit-Learn Preprocessing + Model Pipeline
subtitle: Menggabungkan tahap preprocessing dan estimator/model ke dalam satu objek Pipeline agar pelatihan dan prediksi berjalan terpadu.
type: helper
category: feature-engineering-pipeline
stack: [python, scikit-learn]
tags: [pipeline, preprocessing, modeling, scikit-learn, leakage-free]
assumptions:
  - "Use-case: Dipakai saat melatih model machine learning agar seluruh langkah preprocessing selalu terikat dengan model dan dijalankan dalam urutan yang sama."
  - "Apa: Fungsi ini membungkus objek preprocessor (misalnya ColumnTransformer atau scaler) dan estimator model ke dalam satu sklearn Pipeline."
  - "Kenapa: Memisahkan fit_transform() secara manual rawan memicu data leakage atau lupa menerapkan transformasi yang sama saat prediksi data baru maupun cross-validation."
  - "Bagaimana: Berikan objek preprocessor yang belum di-fit serta instance estimator model (seperti LogisticRegression atau Ridge), lalu panggil .fit(X_train, y_train) dan .predict(X_test)."
notes: Saat dipakai bersama cross_val_score atau GridSearchCV, Pipeline otomatis melakukan fit preprocessor hanya pada fold train di tiap iterasi.
---

```python
from sklearn.base import BaseEstimator  # Mengimpor tipe dasar estimator scikit-learn untuk anotasi tipe
from sklearn.pipeline import Pipeline  # Mengimpor kelas Pipeline dari scikit-learn


def make_model_pipeline(  # Mendefinisikan fungsi pembuat pipeline gabungan preprocessing dan model
    preprocessor: BaseEstimator,  # Objek transformer/preprocessor (misalnya ColumnTransformer atau imputer)
    estimator: BaseEstimator,  # Objek model/estimator scikit-learn yang memiliki metode fit dan predict
) -> Pipeline:  # Mengembalikan objek Pipeline siap latih
    return Pipeline([  # Membuat pipeline berurutan dari langkah preprocessing ke langkah model
        ("preprocessor", preprocessor),  # Langkah pertama: membersihkan dan mentransformasi fitur input
        ("model", estimator),  # Langkah kedua: melatih dan memakai estimator pada fitur yang sudah diproses
    ])  # Menutup pembuatan Pipeline
```
