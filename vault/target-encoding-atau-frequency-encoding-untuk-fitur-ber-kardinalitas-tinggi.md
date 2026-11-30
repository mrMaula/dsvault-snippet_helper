---
id: target-encoding-atau-frequency-encoding-untuk-fitur-ber-kardinalitas-tinggi
title: Target Encoding & Frequency Encoding for High-Cardinality Features
subtitle: Mengubah kolom kategori dengan banyak nilai unik (seperti kota, produk, atau merchant) memakai rata-rata target (smoothing) atau frekuensi kemunculan.
type: helper
category: feature-engineering-pipeline
stack: [python, pandas, numpy]
tags:
  [encoding, target-encoding, frequency-encoding, high-cardinality, features]
assumptions:
  - "Use-case: Dipakai ketika kolom kategorikal memiliki puluhan hingga ribuan nilai unik sehingga one-hot encoding akan menghasilkan terlalu banyak kolom."
  - "Apa: Menyediakan fit_frequency_encoding dan fit_target_encoding berbasis data train yang mengembalikan pemetaan dictionary serta fungsi transform untuk diterapkan ke data train/val/test."
  - "Kenapa: Target encoding dengan smoothing menyeimbangkan rata-rata target per kategori dengan rata-rata target global agar kategori yang muncul sedikit tidak terlalu ekstrem, sementara pemetaan dari train mencegah kebocoran data."
  - "Bagaimana: Hitung pemetaan (mapping) menggunakan data train saja (X_train dan y_train), lalu terapkan ke data train, validation, dan test menggunakan apply_encoding_map()."
notes: Untuk target klasifikasi biner, pastikan y_train berupa angka 0 dan 1 (atau nilai numerik) sebelum menghitung target encoding.
---

```python
import numpy as np  # Mengimpor numpy untuk nilai NaN dan perhitungan numerik
import pandas as pd  # Mengimpor pandas untuk menghitung frekuensi dan rata-rata target per kategori


def fit_frequency_encoding(series: pd.Series, normalize: bool = False) -> tuple[dict, float]:  # Mendefinisikan fungsi pembuat mapping frekuensi kategori
    vc = series.value_counts(dropna=True, normalize=normalize)  # Menghitung jumlah kemunculan (atau proporsi jika normalize=True) tiap kategori
    mapping = vc.to_dict()  # Mengubah hasil Series menjadi dictionary {kategori: frekuensi}
    default_val = 0.0  # Nilai bawaan untuk kategori baru yang tidak ada di data train
    return mapping, default_val  # Mengembalikan mapping frekuensi dan nilai default


def fit_target_encoding(  # Mendefinisikan fungsi pembuat target encoding dengan smoothing
    series: pd.Series,  # Kolom fitur kategorikal pada data train
    target: pd.Series,  # Kolom target numerik pada data train (selaras indeksnya dengan series)
    smoothing: float = 10.0,  # Kekuatan smoothing; semakin besar semakin mendekati rata-rata target global
) -> tuple[dict, float]:  # Mengembalikan dictionary pemetaan per kategori dan nilai rata-rata global sebagai default
    y_num = pd.to_numeric(target, errors="coerce")  # Memastikan target berada dalam bentuk numerik
    global_mean = float(y_num.mean())  # Menghitung rata-rata target keseluruhan pada data train
    df_tmp = pd.DataFrame({"_cat": series, "_y": y_num}).dropna(subset=["_cat", "_y"])  # Menyatukan kategori dan target lalu membuang baris kosong
    stats = df_tmp.groupby("_cat")["_y"].agg(["count", "mean"])  # Menghitung jumlah sampel (count) dan rata-rata target (mean) per kategori
    smooth_weight = 1.0 / (1.0 + np.exp(-(stats["count"] - 1.0) / max(smoothing, 1e-6)))  # Menghitung bobot kepercayaan berbasis jumlah sampel tiap kategori
    encoded = smooth_weight * stats["mean"] + (1.0 - smooth_weight) * global_mean  # Menggabungkan rata-rata kategori dan rata-rata global secara mulus
    return encoded.to_dict(), global_mean  # Mengembalikan mapping hasil target encoding beserta rata-rata global


def apply_encoding_map(series: pd.Series, mapping: dict, default_val: float = 0.0) -> pd.Series:  # Mendefinisikan fungsi penerapan hasil encoding ke Series baru
    return series.map(mapping).fillna(default_val).astype(float)  # Memetakan kategori ke nilai encode dan mengisi kategori baru/kosong dengan default_val
```
