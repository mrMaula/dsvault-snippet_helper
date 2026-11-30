---
id: learning-curve-dan-validation-curve-untuk-cek-underfitting-vs-overfitting
title: Learning Curve & Validation Curve to Diagnose Underfitting vs Overfitting
subtitle: Menghitung data learning curve (terhadap ukuran data latih) dan validation curve (terhadap nilai hyperparameter) untuk mendiagnosis underfitting atau overfitting.
type: helper
category: model-evaluation-diagnostics
stack: [python, numpy, pandas, scikit-learn]
tags: [learning-curve, validation-curve, overfitting, underfitting, diagnostics]
assumptions:
  - "Use-case: Dipakai saat model mengalami performa kurang memuaskan untuk mengetahui apakah masalahnya kurang data/model terlalu sederhana (underfitting) atau model terlalu menghafal data latih (overfitting)."
  - "Apa: Menyediakan compute_learning_curve (mengukur skor train & CV seiring bertambahnya ukuran sampel latih) dan compute_validation_curve (mengukur skor train & CV pada berbagai nilai satu hyperparameter)."
  - "Kenapa: Jika skor train dan validasi sama-sama rendah, model cenderung underfitting; jika skor train jauh lebih tinggi daripada validasi, model cenderung overfitting."
  - "Bagaimana: Berikan estimator/Pipeline, X, y, parameter ukuran/hyperparameter yang diuji, scoring metrik, dan cv splitter atau jumlah fold."
notes: Fungsi ini mengembalikan DataFrame ringkasan rata-rata dan standar deviasi skor train serta validasi agar mudah diplot atau diinspeksi.
---

```python
import numpy as np  # Mengimpor numpy untuk menghitung rata-rata dan standar deviasi skor antar-fold
import pandas as pd  # Mengimpor pandas untuk menyusun tabel hasil kurva pembelajaran/validasi
from sklearn.base import BaseEstimator  # Mengimpor kelas dasar estimator scikit-learn
from sklearn.model_selection import learning_curve, validation_curve  # Mengimpor fungsi learning_curve dan validation_curve dari scikit-learn


def compute_learning_curve(  # Mendefinisikan fungsi penghitung data learning curve terhadap ukuran data latih
    estimator: BaseEstimator,  # Model atau Pipeline yang diuji
    X,  # Data fitur input
    y,  # Target/label yang selaras dengan X
    train_sizes: np.ndarray | list[float] | None = None,  # Proporsi atau jumlah sampel latih yang diuji
    scoring: str = "f1_weighted",  # Nama metrik scoring scikit-learn
    cv=5,  # Objek CV splitter atau jumlah fold (default 5)
    n_jobs: int = 1,  # Jumlah proses paralel (default 1 agar aman di resource terbatas)
) -> pd.DataFrame:  # Mengembalikan DataFrame berisi ukuran sampel serta mean/std skor train dan CV
    sizes_arg = train_sizes if train_sizes is not None else np.linspace(0.2, 1.0, 5)  # Menetapkan 5 titik proporsi data latih dari 20% hingga 100%
    train_sizes_abs, train_scores, val_scores = learning_curve(  # Menghitung skor train dan validasi di tiap ukuran sampel latih
        estimator=estimator,  # Estimator/pipeline yang dievaluasi
        X=X,  # Matriks/DataFrame fitur
        y=y,  # Target
        train_sizes=sizes_arg,  # Ukuran sampel latih yang diuji
        scoring=scoring,  # Metrik evaluasi
        cv=cv,  # Skema cross-validation
        n_jobs=n_jobs,  # Paralelisme proses
    )  # Menutup pemanggilan learning_curve
    return pd.DataFrame({  # Menyusun hasil ke dalam tabel ringkas
        "train_size": train_sizes_abs,  # Jumlah absolut sampel latih pada tiap titik kurva
        "train_mean": np.mean(train_scores, axis=1).round(4),  # Rata-rata skor data latih lintas fold
        "train_std": np.std(train_scores, axis=1, ddof=1).round(4),  # Standar deviasi skor data latih lintas fold
        "val_mean": np.mean(val_scores, axis=1).round(4),  # Rata-rata skor validasi silang lintas fold
        "val_std": np.std(val_scores, axis=1, ddof=1).round(4),  # Standar deviasi skor validasi silang lintas fold
    })  # Menutup DataFrame hasil learning curve


def compute_validation_curve(  # Mendefinisikan fungsi penghitung validation curve terhadap rentang nilai satu hyperparameter
    estimator: BaseEstimator,  # Model atau Pipeline yang diuji
    X,  # Data fitur input
    y,  # Target/label
    param_name: str,  # Nama hyperparameter di estimator (atau langkah pipeline, mis. 'model__max_depth')
    param_range: list | np.ndarray,  # Daftar nilai hyperparameter yang ingin diuji
    scoring: str = "f1_weighted",  # Nama metrik scoring scikit-learn
    cv=5,  # Objek CV splitter atau jumlah fold (default 5)
    n_jobs: int = 1,  # Jumlah proses paralel (default 1)
) -> pd.DataFrame:  # Mengembalikan DataFrame berisi nilai parameter serta mean/std skor train dan CV
    train_scores, val_scores = validation_curve(  # Mengevaluasi performa train dan validasi untuk setiap nilai hyperparameter
        estimator=estimator,  # Estimator/pipeline dasar
        X=X,  # Data fitur
        y=y,  # Target
        param_name=param_name,  # Nama parameter yang divariasikan
        param_range=param_range,  # Nilai-nilai kandidat parameter
        scoring=scoring,  # Metrik evaluasi
        cv=cv,  # Skema cross-validation
        n_jobs=n_jobs,  # Paralelisme proses
    )  # Menutup pemanggilan validation_curve
    return pd.DataFrame({  # Menyusun hasil ke dalam tabel ringkas
        "param_value": list(param_range),  # Nilai hyperparameter yang diuji
        "train_mean": np.mean(train_scores, axis=1).round(4),  # Rata-rata skor train lintas fold
        "train_std": np.std(train_scores, axis=1, ddof=1).round(4),  # Standar deviasi skor train lintas fold
        "val_mean": np.mean(val_scores, axis=1).round(4),  # Rata-rata skor validasi lintas fold
        "val_std": np.std(val_scores, axis=1, ddof=1).round(4),  # Standar deviasi skor validasi lintas fold
    })  # Menutup DataFrame hasil validation curve
```
