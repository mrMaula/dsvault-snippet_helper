---
id: confidence-interval-dan-bootstrap-estimasi-metrik-statistik
title: Confidence Interval & Bootstrap Estimation for Metrics / Statistics
subtitle: Menghitung interval kepercayaan (confidence interval) dan estimasi bootstrap untuk rata-rata, median, atau fungsi statistik kustom.
type: helper
category: statistics-experimentation
stack: [python, numpy]
tags: [statistics, bootstrap, confidence-interval, ci, estimation, uncertainty]
assumptions:
  - "Use-case: Dipakai saat ingin melaporkan ketidakpastian (uncertainty) suatu statistik atau metrik evaluasi (seperti mean, median, atau selisih metrik) tanpa bergantung ketat pada asumsi bentuk distribusi tertentu."
  - "Apa: Fungsi ini melakukan resampling acak dengan pengembalian (bootstrap) sebanyak n_boot kali, lalu mengembalikan estimasi titik (point estimate) dan batas bawah-atas interval kepercayaan (CI)."
  - "Kenapa: Satu angka estimasi saja tidak menunjukkan seberapa lebar rentang ketidakpastian akibat ukuran sampel terbatas; bootstrap CI memberikan rentang nilai yang lebih informatif."
  - "Bagaimana: Masukkan array/Series numerik (values), pilih stat_fn ('mean', 'median', atau fungsi kustom yang menerima array dan mengembalikan float), atur confidence (default 0.95 untuk 95% CI), n_boot (default 2000), dan random_state."
notes: Semakin kecil ukuran sampel asli atau semakin besar varians data, rentang interval kepercayaan bootstrap akan semakin lebar.
---

```python
from typing import Callable  # Mengimpor Callable untuk mendukung fungsi statistik kustom
import numpy as np  # Mengimpor numpy untuk resampling bootstrap dan perhitungan persentil CI


def bootstrap_ci(  # Mendefinisikan fungsi estimasi statistik dan confidence interval menggunakan bootstrap
    values,  # Sampel data numerik input (1D array/list/Series)
    stat_fn: str | Callable[[np.ndarray], float] = "mean",  # Nama statistik ('mean'/'median') atau fungsi kustom (arr -> float)
    confidence: float = 0.95,  # Tingkat kepercayaan interval (default 0.95 berarti 95% CI)
    n_boot: int = 2000,  # Jumlah sampel bootstrap yang dibangkitkan (default 2000)
    random_state: int = 42,  # Seed acak agar hasil resampling bootstrap dapat direplikasi
) -> dict[str, float]:  # Mengembalikan dictionary berisi estimate, ci_lower, dan ci_upper
    arr = np.asarray(values, dtype=float)  # Mengonversi input menjadi numpy array bertipe float
    arr = arr[~np.isnan(arr)]  # Membuang nilai NaN agar tidak merusak perhitungan statistik
    if len(arr) == 0:  # Memastikan array memiliki data valid
        raise ValueError("Data input tidak memiliki nilai numerik valid untuk bootstrap.")  # Melempar error jika seluruh nilai kosong
    if isinstance(stat_fn, str):  # Jika stat_fn diberikan sebagai nama string bawaan
        key = stat_fn.lower().strip()  # Menormalkan nama statistik menjadi huruf kecil
        if key == "mean":  # Jika memakai rata-rata
            fn: Callable[[np.ndarray], float] = lambda x: float(np.mean(x))  # Mendefinisikan fungsi rata-rata
        elif key == "median":  # Jika memakai median
            fn = lambda x: float(np.median(x))  # Mendefinisikan fungsi median
        else:  # Jika nama statistik tidak dikenali
            raise ValueError(f"Statistik bawaan tidak didukung: '{stat_fn}'")  # Melempar error jika nama statistik salah
    else:  # Jika stat_fn sudah berupa fungsi kustom yang dapat dipanggil
        fn = stat_fn  # Menggunakan fungsi kustom secara langsung
    rng = np.random.default_rng(random_state)  # Membuat generator angka acak modern NumPy dengan seed tetap
    n = len(arr)  # Menentukan jumlah sampel pada data asli
    boot_stats = np.empty(n_boot, dtype=float)  # Menyiapkan array kosong untuk menampung hasil statistik tiap iterasi bootstrap
    for i in range(n_boot):  # Melakukan perulangan sebanyak n_boot kali
        sample = rng.choice(arr, size=n, replace=True)  # Mengambil sampel acak berukuran n dengan pengembalian (sampling with replacement)
        boot_stats[i] = fn(sample)  # Menghitung nilai statistik pada sampel bootstrap ke-i
    alpha = 1.0 - confidence  # Menghitung sisa probabilitas ekor distribusi (misalnya 0.05 untuk 95% CI)
    lower_pct = (alpha / 2.0) * 100.0  # Persentil batas bawah (misalnya 2.5% untuk 95% CI)
    upper_pct = (1.0 - alpha / 2.0) * 100.0  # Persentil batas atas (misalnya 97.5% untuk 95% CI)
    return {  # Mengembalikan estimasi titik dan batas bawah-atas interval kepercayaan
        "estimate": round(fn(arr), 4),  # Nilai statistik pada data asli
        "ci_lower": round(float(np.percentile(boot_stats, lower_pct)), 4),  # Batas bawah interval kepercayaan
        "ci_upper": round(float(np.percentile(boot_stats, upper_pct)), 4),  # Batas atas interval kepercayaan
    }  # Menutup dictionary hasil bootstrap CI
```
