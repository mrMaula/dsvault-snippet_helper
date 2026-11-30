---
id: deteksi-dan-penanganan-outlier-iqr-z-score-clipping-winsorization
title: Detect & Handle Outliers (IQR, Z-Score, Clipping)
subtitle: Mendeteksi nilai ekstrem (outlier) memakai metode IQR atau Z-score, lalu membatasi nilainya (clipping) agar tidak merusak analisis.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas, numpy]
tags: [outlier, iqr, z-score, clipping, winsorization, cleaning]
assumptions:
  - "Use-case: Dipakai pada kolom numerik kontinu (seperti harga, durasi, atau nilai transaksi) yang memiliki lonjakan nilai ekstrem akibat input salah atau kasus langka."
  - "Apa: Fungsi ini menghitung batas bawah dan atas menggunakan metode 'iqr' (kuartil) atau 'zscore' (standar deviasi), lalu membatasi nilai di luar batas tersebut (clipping) atau mengembalikannya sebagai NaN."
  - "Kenapa: Nilai ekstrem dapat menarik rata-rata dan memengaruhi model sensitif skala seperti regresi linear atau KNN."
  - "Bagaimana: Masukkan DataFrame dan nama kolom numerik (col). Pilih method='iqr' (lebih tahan terhadap outlier ekstrem) atau 'zscore', lalu atur action='clip' (membatasi ke batas bawah/atas) atau 'nan'."
notes: Untuk distribusi sangat miring (skewed), metode IQR dengan factor=1.5 umumnya lebih aman dibanding Z-score.
---

```python
import numpy as np  # Mengimpor numpy untuk perhitungan numerik dan nilai NaN
import pandas as pd  # Mengimpor pandas untuk manipulasi kolom DataFrame


def handle_outliers(  # Mendefinisikan fungsi deteksi dan penanganan outlier pada kolom numerik
    df: pd.DataFrame,  # DataFrame input yang akan diproses
    col: str,  # Nama kolom numerik target
    method: str = "iqr",  # Metode deteksi outlier: 'iqr' atau 'zscore'
    factor: float = 1.5,  # Pengali batas: default 1.5 untuk IQR atau 3.0 untuk Z-score
    action: str = "clip",  # Tindakan pada outlier: 'clip' (membatasi nilai) atau 'nan' (mengubah menjadi NaN)
) -> pd.DataFrame:  # Mengembalikan DataFrame dengan outlier yang sudah ditangani
    out = df.copy()  # Menyalin DataFrame agar data asli tidak termodifikasi
    series = pd.to_numeric(out[col], errors="coerce")  # Memastikan kolom dibaca sebagai numerik dan nilai tidak valid menjadi NaN
    mode = method.lower().strip()  # Menyeragamkan nama metode ke huruf kecil
    if mode == "iqr":  # Jika memakai metode Interquartile Range (Q1 - Q3)
        q1 = series.quantile(0.25)  # Menghitung kuartil pertama (persentil ke-25)
        q3 = series.quantile(0.75)  # Menghitung kuartil ketiga (persentil ke-75)
        iqr = q3 - q1  # Menghitung rentang antarkuartil (IQR)
        lower = q1 - factor * iqr  # Menghitung batas bawah normal
        upper = q3 + factor * iqr  # Menghitung batas atas normal
    elif mode == "zscore":  # Jika memakai metode Z-score (jarak dari rata-rata dalam satuan std)
        mean = series.mean()  # Menghitung rata-rata kolom
        std = series.std(ddof=0)  # Menghitung standar deviasi populasi kolom
        if std == 0 or pd.isna(std):  # Mencegah pembagian dengan nol jika seluruh nilai sama atau kosong
            out[col] = series  # Mengembalikan seri numerik tanpa perubahan batas
            return out  # Keluar dari fungsi lebih awal
        lower = mean - factor * std  # Menghitung batas bawah berdasarkan Z-score
        upper = mean + factor * std  # Menghitung batas atas berdasarkan Z-score
    else:  # Menangani pilihan metode yang tidak dikenali
        raise ValueError(f"Metode outlier tidak didukung: {method}")  # Melempar error jika metode bukan 'iqr' atau 'zscore'
    if action == "clip":  # Jika memilih membatasi nilai ekstrem ke batas bawah dan atas
        out[col] = series.clip(lower=lower, upper=upper)  # Memotong nilai di bawah lower menjadi lower dan di atas upper menjadi upper
    elif action == "nan":  # Jika memilih mengganti nilai outlier menjadi NaN
        out[col] = series.where((series >= lower) & (series <= upper), np.nan)  # Mempertahankan nilai di dalam rentang dan mengubah sisanya ke NaN
    else:  # Menangani pilihan aksi yang tidak valid
        raise ValueError(f"Aksi outlier tidak didukung: {action}")  # Memberi pesan error jika aksi bukan 'clip' atau 'nan'
    return out  # Mengembalikan DataFrame hasil penanganan outlier
```
