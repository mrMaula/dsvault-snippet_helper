---
id: uji-beda-multi-kelompok-anova-kruskal-wallis-dan-uji-independensi-kategorikal-chi-square
title: Multi-Group Comparison (One-Way ANOVA / Kruskal-Wallis) & Chi-Square Independence Test
subtitle: Membandingkan nilai numerik lintas tiga kelompok atau lebih (ANOVA / Kruskal-Wallis) dan menguji keterkaitan antar-variabel kategorikal (Chi-square).
type: helper
category: statistics-experimentation
stack: [python, numpy, pandas, scipy]
tags:
  [
    statistics,
    anova,
    kruskal-wallis,
    chi-square,
    categorical,
    hypothesis-testing,
  ]
assumptions:
  - "Use-case: Dipakai saat membandingkan rata-rata/median skor di >= 3 kelompok (seperti 3 varian eksperimen atau 4 wilayah) atau saat menguji apakah dua kolom kategori saling berhubungan (seperti segmen pelanggan vs status konversi)."
  - "Apa: Menyediakan compare_multiple_groups (one-way ANOVA atau Kruskal-Wallis) dan chi_square_independence (uji Chi-square pada tabel kontingensi dua kolom kategorikal)."
  - "Kenapa: Menjalankan banyak uji berpasangan satu per satu meningkatkan risiko false positive (family-wise error); ANOVA/Kruskal-Wallis menguji perbedaan lintas kelompok secara global terlebih dahulu."
  - "Bagaimana: Untuk multi-kelompok, berikan daftar array/Series numerik (*groups) dan pilih method ('anova' atau 'kruskal'). Untuk Chi-square, berikan DataFrame beserta nama dua kolom kategorikal (col_a dan col_b)."
notes: Kruskal-Wallis cocok sebagai alternatif non-parametrik one-way ANOVA ketika distribusi tidak normal atau terdapat outlier kuat.
---

```python
import numpy as np  # Mengimpor numpy untuk membersihkan nilai kosong pada tiap kelompok
import pandas as pd  # Mengimpor pandas untuk menyusun tabel kontingensi pada uji Chi-square
from scipy import stats  # Mengimpor scipy.stats untuk one-way ANOVA, Kruskal-Wallis, dan Chi-square


def compare_multiple_groups(*groups, method: str = "kruskal", alpha: float = 0.05) -> dict:  # Mendefinisikan fungsi uji beda >= 3 kelompok
    cleaned_groups = []  # Menyiapkan list kelompok yang nilai NaN-nya sudah dibersihkan
    for grp in groups:  # Melakukan iterasi pada setiap kelompok input
        arr = np.asarray(grp, dtype=float)  # Mengonversi kelompok menjadi array float
        arr = arr[~np.isnan(arr)]  # Membuang nilai NaN pada kelompok ini
        if len(arr) == 0:  # Memastikan tidak ada kelompok yang kosong seluruhnya
            raise ValueError("Setiap kelompok harus memiliki minimal 1 nilai numerik valid.")  # Memberi pesan error jika ada kelompok kosong
        cleaned_groups.append(arr)  # Menyimpan array bersih ke daftar kelompok
    if len(cleaned_groups) < 2:  # Memastikan jumlah kelompok minimal 2
        raise ValueError("Diperlukan minimal 2 kelompok untuk melakukan uji perbandingan.")  # Memberi pesan error jika kelompok kurang dari 2
    mode = method.lower().strip()  # Menormalkan nama metode uji menjadi huruf kecil
    if mode == "anova":  # Jika memakai one-way ANOVA (parametrik)
        stat, p_val = stats.f_oneway(*cleaned_groups)  # Menghitung statistik F dan p-value one-way ANOVA
        test_name = "one_way_anova"  # Menetapkan label nama uji
    elif mode in {"kruskal", "kruskal-wallis"}:  # Jika memakai Kruskal-Wallis H-test (non-parametrik berbasis rank)
        stat, p_val = stats.kruskal(*cleaned_groups)  # Menghitung statistik H dan p-value Kruskal-Wallis
        test_name = "kruskal_wallis"  # Menetapkan label nama uji
    else:  # Menangani nama metode yang tidak didukung
        raise ValueError(f"Metode uji multi-kelompok tidak didukung: '{method}'")  # Melempar error jika metode bukan 'anova' atau 'kruskal'
    return {  # Mengembalikan hasil uji multi-kelompok
        "test": test_name,  # Nama uji yang digunakan
        "n_groups": len(cleaned_groups),  # Jumlah kelompok yang dibandingkan
        "group_medians": [round(float(np.median(g)), 4) for g in cleaned_groups],  # Daftar median tiap kelompok
        "statistic": round(float(stat), 4),  # Nilai statistik uji (F atau H)
        "p_value": round(float(p_val), 6),  # Nilai p-value uji
        "significant": bool(p_val < alpha),  # True jika terdapat perbedaan signifikan antar-kelompok pada taraf alpha
    }  # Menutup dictionary hasil uji multi-kelompok


def chi_square_independence(df: pd.DataFrame, col_a: str, col_b: str, alpha: float = 0.05) -> dict:  # Mendefinisikan fungsi uji independensi Chi-square antar dua kolom kategori
    contingency = pd.crosstab(df[col_a], df[col_b])  # Membuat tabel kontingensi frekuensi silang antara col_a dan col_b
    chi2, p_val, dof, _ = stats.chi2_contingency(contingency)  # Menghitung statistik Chi-square, p-value, dan derajat bebas (degrees of freedom)
    return {  # Mengembalikan ringkasan uji Chi-square
        "test": "chi_square_independence",  # Nama uji statistik
        "chi2": round(float(chi2), 4),  # Nilai statistik Chi-square
        "dof": int(dof),  # Derajat bebas (degrees of freedom) tabel kontingensi
        "p_value": round(float(p_val), 6),  # Nilai p-value uji independensi
        "dependent_at_alpha": bool(p_val < alpha),  # True jika dua variabel kategori tampak saling terkait/tidak independen
    }  # Menutup dictionary hasil uji Chi-square
```
