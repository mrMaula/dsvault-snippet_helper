---
id: scaling-fitur-numerik-standardscaler-minmaxscaler-robustscaler
title: Numeric Feature Scaling (StandardScaler, MinMaxScaler, RobustScaler)
subtitle: Menyamakan skala fitur numerik menggunakan StandardScaler, MinMaxScaler, atau RobustScaler agar model lebih stabil.
type: helper
category: feature-engineering-pipeline
stack: [python, scikit-learn]
tags:
  [
    scaling,
    standard-scaler,
    minmax-scaler,
    robust-scaler,
    preprocessing,
    numeric,
  ]
assumptions:
  - "Use-case: Dipakai pada fitur numerik sebelum melatih model yang sensitif terhadap skala fitur seperti regresi linear/logistik, SVM, KNN, atau neural network."
  - "Apa: Fungsi ini membuat objek scaler dari scikit-learn sesuai pilihan ('standard' untuk z-score, 'minmax' untuk rentang [0, 1], atau 'robust' untuk berbasis median dan IQR)."
  - "Kenapa: Fitur berskala besar (seperti pendapatan dalam jutaan) dapat mendominasi fitur berskala kecil (seperti rasio 0-1) jika tidak disamakan skalanya."
  - "Bagaimana: Buat scaler dengan get_scaler(method), panggil .fit_transform(X_train) pada data latih, lalu panggil .transform(X_test) pada data uji menggunakan objek scaler yang sama."
notes: Model berbasis pohon (seperti Decision Tree, Random Forest, atau Gradient Boosting) umumnya tidak membutuhkan feature scaling.
---

```python
from sklearn.preprocessing import MinMaxScaler, RobustScaler, StandardScaler  # Mengimpor tiga jenis scaler fitur numerik dari scikit-learn


def get_scaler(method: str = "standard"):  # Mendefinisikan fungsi pembuat objek scaler fitur numerik
    mode = method.lower().strip()  # Menormalkan nama metode scaling menjadi huruf kecil tanpa spasi
    if mode == "standard":  # Jika memilih StandardScaler (mengubah data agar mean=0 dan std=1)
        return StandardScaler()  # Mengembalikan instance StandardScaler
    if mode == "minmax":  # Jika memilih MinMaxScaler (menskalakan nilai ke rentang [0, 1])
        return MinMaxScaler()  # Mengembalikan instance MinMaxScaler
    if mode == "robust":  # Jika memilih RobustScaler (menskalakan memakai median dan IQR agar tahan outlier)
        return RobustScaler()  # Mengembalikan instance RobustScaler
    raise ValueError(f"Metode scaling tidak dikenal: '{method}'")  # Melempar error jika pilihan metode di luar yang didukung
```
