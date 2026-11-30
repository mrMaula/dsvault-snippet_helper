---
id: hyperparameter-tuning-cepat-gridsearchcv-randomizedsearchcv-optuna-loop-ringkas
title: Fast Hyperparameter Tuning (GridSearchCV / RandomizedSearchCV / Optuna Loop)
subtitle: Menjalankan pencarian hyperparameter secara ringkas memakai GridSearchCV, RandomizedSearchCV, atau loop Optuna agar mudah diuji coba.
type: helper
category: modeling-baseline
stack: [python, scikit-learn, optuna]
tags:
  [
    hyperparameter-tuning,
    gridsearchcv,
    randomizedsearchcv,
    optuna,
    optimization,
  ]
assumptions:
  - "Use-case: Dipakai setelah model baseline bekerja dengan baik untuk mencari kombinasi hyperparameter (seperti kedalaman pohon, learning rate, atau kekuatan regularisasi) yang lebih optimal."
  - "Apa: Menyediakan tune_sklearn_params (pembungkus GridSearchCV / RandomizedSearchCV) dan tune_with_optuna (loop studi Optuna sederhana yang menerima fungsi objektif pengguna)."
  - "Kenapa: Mengubah hyperparameter secara manual satu per satu memakan waktu dan mudah terlewat; pencarian terstruktur membantu menemukan konfigurasi terbaik secara sistematis."
  - "Bagaimana: Untuk scikit-learn, berikan estimator/pipeline, param_grid/param_distributions, X_train, y_train, scoring, dan search_type ('random' atau 'grid'). Untuk Optuna, berikan objective_fn(trial) dan n_trials."
notes: Gunakan n_iter kecil dan cv=3 atau cv=5 terlebih dahulu saat eksplorasi awal agar waktu komputasi tetap terkendali.
---

```python
from typing import Callable  # Mengimpor Callable untuk menerima fungsi objektif kustom pada Optuna
from sklearn.base import BaseEstimator  # Mengimpor tipe dasar estimator scikit-learn
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV  # Mengimpor pencari hyperparameter grid dan random dari scikit-learn


def tune_sklearn_params(  # Mendefinisikan fungsi tuning hyperparameter untuk estimator/pipeline scikit-learn
    estimator: BaseEstimator,  # Model atau Pipeline scikit-learn yang akan di-tuning
    param_distributions: dict,  # Kamus hyperparameter beserta daftar/distribusi nilai yang diuji
    X_train,  # Fitur data latih
    y_train,  # Target data latih
    scoring: str = "f1_weighted",  # Metrik evaluasi utama untuk memilih parameter terbaik
    search_type: str = "random",  # Jenis pencarian: 'random' (RandomizedSearchCV) atau 'grid' (GridSearchCV)
    n_iter: int = 20,  # Jumlah kombinasi acak yang dicoba jika search_type='random'
    cv: int = 5,  # Jumlah fold cross-validation di dalam proses tuning
    random_state: int = 42,  # Seed acak agar hasil pencarian reproducible
    n_jobs: int = 1,  # Jumlah proses paralel (default 1 agar aman di resource terbatas)
):  # Mengembalikan objek searcher yang sudah di-fit (memiliki .best_estimator_ dan .best_params_)
    mode = search_type.lower().strip()  # Menormalkan jenis pencarian menjadi huruf kecil
    if mode == "random":  # Jika memilih RandomizedSearchCV (lebih cepat pada ruang parameter luas)
        searcher = RandomizedSearchCV(  # Membuat objek RandomizedSearchCV
            estimator=estimator,  # Estimator/pipeline dasar
            param_distributions=param_distributions,  # Ruang parameter yang akan disampel secara acak
            n_iter=n_iter,  # Banyaknya iterasi percobaan kombinasi parameter
            scoring=scoring,  # Metrik acuan seleksi parameter terbaik
            cv=cv,  # Jumlah lipatan cross-validation
            random_state=random_state,  # Mengunci keacakan sampel parameter
            n_jobs=n_jobs,  # Mengatur paralelisme eksekusi
        )  # Menutup inisialisasi RandomizedSearchCV
    elif mode == "grid":  # Jika memilih GridSearchCV (menguji seluruh kombinasi parameter secara menyeluruh)
        searcher = GridSearchCV(  # Membuat objek GridSearchCV
            estimator=estimator,  # Estimator/pipeline dasar
            param_grid=param_distributions,  # Seluruh kombinasi grid parameter yang akan diuji
            scoring=scoring,  # Metrik acuan seleksi parameter terbaik
            cv=cv,  # Jumlah lipatan cross-validation
            n_jobs=n_jobs,  # Mengatur paralelisme eksekusi
        )  # Menutup inisialisasi GridSearchCV
    else:  # Jika jenis pencarian tidak dikenali
        raise ValueError(f"search_type tidak didukung: '{search_type}'")  # Melempar error jika bukan 'random' atau 'grid'
    searcher.fit(X_train, y_train)  # Menjalankan proses pencarian parameter terbaik pada data latih
    return searcher  # Mengembalikan objek searcher lengkap dengan best_params_ dan best_estimator_


def tune_with_optuna(  # Mendefinisikan fungsi loop tuning ringkas menggunakan Optuna
    objective_fn: Callable,  # Fungsi objektif yang menerima objek `trial` dan mengembalikan nilai skor numerik
    direction: str = "maximize",  # Arah optimasi skor objektif: 'maximize' atau 'minimize'
    n_trials: int = 30,  # Jumlah percobaan trial yang akan dijalankan Optuna
    seed: int = 42,  # Seed acak untuk sampler Optuna agar hasil dapat direplikasi
):  # Mengembalikan objek study Optuna setelah seluruh trial selesai
    import optuna  # Mengimpor optuna hanya ketika fungsi tuning Optuna dipanggil
    sampler = optuna.samplers.TPESampler(seed=seed)  # Membuat sampler TPE dengan seed tetap untuk reproduksibilitas
    study = optuna.create_study(direction=direction.lower().strip(), sampler=sampler)  # Membuat studi optimasi baru di memori
    study.optimize(objective_fn, n_trials=n_trials)  # Menjalankan loop optimasi sebanyak n_trials
    return study  # Mengembalikan objek study (akses study.best_params dan study.best_value)
```
