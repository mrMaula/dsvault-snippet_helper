---
id: ringkasan-statistik-deskriptif-lengkap-mean-median-std-min-max-kuantil-skewness
title: Descriptive Statistics Summary (Mean, Median, Std, Min, Max, Quantiles, Skew)
subtitle: Menghitung ringkasan statistik lengkap untuk kolom numerik termasuk rata-rata, median, standar deviasi, kuantil, dan kemiringan distribusi (skewness).
type: helper
category: exploratory-data-analysis
stack: [python, pandas]
tags: [eda, descriptive-stats, summary, quantiles, skewness, numeric]
assumptions:
  - "Use-case: Dipakai saat mengeksplorasi kolom angka untuk memahami sebaran nilai, pusat data, dan tingkat kemiringan distribusi sebelum memilih teknik transformasi atau model."
  - "Apa: Fungsi ini menyusun tabel ringkasan statistik (count, mean, median, std, min, max, kuantil 25%/75%, IQR, dan skewness) untuk seluruh kolom numerik pada DataFrame."
  - "Kenapa: Rata-rata dan standar deviasi mudah terdistorsi oleh nilai ekstrem; membandingkannya dengan median, kuantil, dan skewness membantu melihat apakah data simetris atau miring."
  - "Bagaimana: Masukkan pandas DataFrame; fungsi otomatis memilih kolom bertipe numerik dan mengembalikan tabel ringkasan yang sudah ditranspos (satu baris per kolom fitur)."
notes: Skewness mendekati 0 menandakan distribusi relatif simetris, nilai positif menandakan ekor memanjang ke kanan (right-skewed), dan nilai negatif ke kiri (left-skewed).
---

```python
import pandas as pd  # Mengimpor pandas untuk mengolah DataFrame dan menghitung statistik deskriptif


def descriptive_summary(df: pd.DataFrame) -> pd.DataFrame:  # Mendefinisikan fungsi ringkasan statistik deskriptif kolom numerik
    num_df = df.select_dtypes(include="number")  # Menyaring hanya kolom bertipe numerik dari DataFrame input
    if num_df.empty:  # Mengecek apakah DataFrame tidak memiliki kolom numerik sama sekali
        return pd.DataFrame()  # Mengembalikan DataFrame kosong jika tidak ada kolom angka yang bisa diringkas
    q25 = num_df.quantile(0.25)  # Menghitung kuartil pertama (persentil ke-25) untuk tiap kolom angka
    q50 = num_df.quantile(0.50)  # Menghitung median (persentil ke-50) untuk tiap kolom angka
    q75 = num_df.quantile(0.75)  # Menghitung kuartil ketiga (persentil ke-75) untuk tiap kolom angka
    summary = pd.DataFrame({  # Menyusun tabel ringkasan statistik ke dalam DataFrame baru
        "count": num_df.count(),  # Menghitung jumlah nilai non-kosong pada tiap kolom
        "mean": num_df.mean().round(4),  # Menghitung rata-rata aritmatika dan membulatkannya ke 4 desimal
        "median": q50.round(4),  # Memasukkan nilai median yang sudah dibulatkan ke 4 desimal
        "std": num_df.std().round(4),  # Menghitung standar deviasi sampel dan membulatkannya ke 4 desimal
        "min": num_df.min(),  # Mengambil nilai terkecil pada tiap kolom
        "q25": q25.round(4),  # Memasukkan batas kuartil ke-25
        "q75": q75.round(4),  # Memasukkan batas kuartil ke-75
        "iqr": (q75 - q25).round(4),  # Menghitung rentang antarkuartil (selisih Q75 dan Q25)
        "max": num_df.max(),  # Mengambil nilai terbesar pada tiap kolom
        "skew": num_df.skew().round(4),  # Menghitung kemiringan distribusi (skewness) tiap kolom numerik
    })  # Menutup pembuatan DataFrame ringkasan statistik
    return summary  # Mengembalikan tabel ringkasan statistik deskriptif
```
