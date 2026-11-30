---
id: uji-normalitas-shapiro-wilk-d-agostino-dan-uji-beda-dua-kelompok-t-test-mann-whitney-u
title: Normality Test (Shapiro-Wilk / D'Agostino) & Two-Group Comparison (t-test / Mann-Whitney U)
subtitle: Menguji normalitas distribusi data numerik dan menjalankan uji beda dua kelompok independen secara parametrik (Welch t-test) atau non-parametrik (Mann-Whitney U).
type: helper
category: statistics-experimentation
stack: [python, numpy, scipy]
tags:
  [
    statistics,
    normality,
    shapiro-wilk,
    t-test,
    mann-whitney,
    hypothesis-testing,
  ]
assumptions:
  - "Use-case: Dipakai saat membandingkan nilai metrik/variabel kontinu antara dua kelompok (misalnya kelompok kontrol vs perlakuan atau segmen A vs B) untuk melihat apakah perbedaannya signifikan secara statistik."
  - "Apa: Menyediakan check_normality (memakai Shapiro-Wilk untuk sampel kecil dan D'Agostino normaltest untuk sampel lebih besar) serta compare_two_groups (otomatis memilih Welch t-test atau Mann-Whitney U, atau sesuai pilihan)."
  - "Kenapa: Uji parametrik seperti t-test mengasumsikan distribusi mendekati normal dan varians tidak selalu sama antar-kelompok; bila data sangat miring/tidak normal, Mann-Whitney U lebih sesuai."
  - "Bagaimana: Masukkan dua array/Series numerik (group_a dan group_b). Panggil check_normality() untuk melihat p-value normalitas, lalu panggil compare_two_groups() dengan method='auto', 't-test', atau 'mann-whitney'."
notes: p-value kecil (misalnya < 0.05) pada uji normalitas menolak hipotesis nol bahwa data berdistribusi normal; pada uji beda kelompok, p-value < 0.05 menunjukkan perbedaan signifikan secara statistik pada alpha=0.05.
---

```python
import numpy as np  # Mengimpor numpy untuk membersihkan nilai kosong dan mengonversi array numerik
from scipy import stats  # Mengimpor scipy.stats untuk uji normalitas, t-test, dan Mann-Whitney U


def check_normality(values, alpha: float = 0.05) -> dict:  # Mendefinisikan fungsi uji normalitas distribusi data numerik
    arr = np.asarray(values, dtype=float)  # Mengonversi input menjadi array float
    arr = arr[~np.isnan(arr)]  # Membuang nilai NaN agar uji statistik tidak gagal
    if len(arr) < 8:  # Jika jumlah sampel terlalu sedikit (kurang dari 8)
        stat, p_val = stats.shapiro(arr)  # Menggunakan uji Shapiro-Wilk yang cocok untuk sampel kecil
        test_name = "shapiro_wilk"  # Mencatat nama uji yang dipakai
    elif len(arr) <= 5000:  # Jika ukuran sampel berada di rentang menengah (8 sampai 5000)
        stat, p_val = stats.shapiro(arr)  # Menggunakan Shapiro-Wilk sebagai uji normalitas yang kuat
        test_name = "shapiro_wilk"  # Mencatat nama uji yang dipakai
    else:  # Jika jumlah sampel lebih dari 5000 observasi
        stat, p_val = stats.normaltest(arr)  # Menggunakan uji D'Agostino-Pearson untuk sampel besar
        test_name = "dagostino_k2"  # Mencatat nama uji yang dipakai
    return {  # Mengembalikan ringkasan hasil uji normalitas
        "test": test_name,  # Nama metode uji normalitas
        "n": int(len(arr)),  # Jumlah observasi valid yang diuji
        "statistic": round(float(stat), 4),  # Nilai statistik uji
        "p_value": round(float(p_val), 6),  # Nilai p-value dengan presisi 6 desimal
        "is_normal_at_alpha": bool(p_val >= alpha),  # True jika gagal menolak normalitas (data cukup konsisten dengan distribusi normal)
    }  # Menutup dictionary hasil uji normalitas


def compare_two_groups(  # Mendefinisikan fungsi uji beda dua kelompok independen
    group_a,  # Sampel data numerik kelompok pertama
    group_b,  # Sampel data numerik kelompok kedua
    method: str = "auto",  # Pilihan metode: 'auto' (cek normalitas dulu), 't-test' (Welch), atau 'mann-whitney'
    alpha: float = 0.05,  # Tingkat signifikansi alpha (default 0.05)
) -> dict:  # Mengembalikan hasil statistik uji beda dua kelompok
    a = np.asarray(group_a, dtype=float)  # Mengonversi kelompok A ke array float
    b = np.asarray(group_b, dtype=float)  # Mengonversi kelompok B ke array float
    a = a[~np.isnan(a)]  # Membuang nilai NaN pada kelompok A
    b = b[~np.isnan(b)]  # Membuang nilai NaN pada kelompok B
    chosen = method.lower().strip()  # Menormalkan nama metode uji menjadi huruf kecil
    if chosen == "auto":  # Jika memilih penentuan otomatis berdasarkan normalitas kedua kelompok
        norm_a = check_normality(a, alpha=alpha)["is_normal_at_alpha"]  # Mengecek apakah kelompok A mendekati normal
        norm_b = check_normality(b, alpha=alpha)["is_normal_at_alpha"]  # Mengecek apakah kelompok B mendekati normal
        chosen = "t-test" if (norm_a and norm_b) else "mann-whitney"  # Memakai Welch t-test jika keduanya normal, atau Mann-Whitney U jika tidak
    if chosen in {"t-test", "ttest", "welch"}:  # Jika menjalankan Welch two-sample t-test (tidak mengasumsikan varians sama)
        stat, p_val = stats.ttest_ind(a, b, equal_var=False)  # Menghitung statistik t dan p-value Welch t-test
        test_label = "welch_t_test"  # Menetapkan label uji
    elif chosen in {"mann-whitney", "mannwhitney", "u-test"}:  # Jika menjalankan uji non-parametrik Mann-Whitney U
        stat, p_val = stats.mannwhitneyu(a, b, alternative="two-sided")  # Menghitung statistik U dan p-value dua sisi
        test_label = "mann_whitney_u"  # Menetapkan label uji
    else:  # Menangani nama metode yang tidak dikenal
        raise ValueError(f"Metode uji dua kelompok tidak didukung: '{method}'")  # Melempar error jika metode di luar daftar
    return {  # Mengembalikan ringkasan perbandingan dua kelompok
        "test": test_label,  # Nama uji statistik yang dijalankan
        "n_a": int(len(a)),  # Jumlah sampel kelompok A
        "n_b": int(len(b)),  # Jumlah sampel kelompok B
        "mean_a": round(float(np.mean(a)), 4),  # Rata-rata kelompok A
        "mean_b": round(float(np.mean(b)), 4),  # Rata-rata kelompok B
        "median_a": round(float(np.median(a)), 4),  # Median kelompok A
        "median_b": round(float(np.median(b)), 4),  # Median kelompok B
        "statistic": round(float(stat), 4),  # Nilai statistik uji
        "p_value": round(float(p_val), 6),  # Nilai p-value uji
        "significant": bool(p_val < alpha),  # True jika perbedaan signifikan secara statistik pada taraf alpha
    }  # Menutup dictionary hasil uji dua kelompok
```
