---
id: matriks-korelasi-numerik-dan-daftar-pasangan-fitur-dengan-korelasi-tinggi
title: Numeric Correlation Matrix & High-Correlation Feature Pairs
subtitle: Menghitung matriks korelasi antar-kolom numerik dan menyaring pasangan fitur yang korelasinya melebihi ambang batas tertentu.
type: helper
category: exploratory-data-analysis
stack: [python, pandas, numpy]
tags: [eda, correlation, multicollinearity, pearson, spearman, features]
assumptions:
  - "Use-case: Dipakai saat eksplorasi fitur numerik untuk menemukan fitur yang berkorelasi kuat dengan target atau mendeteksi multikolinearitas/redundansi antar-fitur."
  - "Apa: Fungsi ini menghitung matriks korelasi ('pearson' atau 'spearman') lalu mengembalikan daftar pasangan kolom (tanpa duplikat terbalik) yang nilai absolut korelasinya >= threshold."
  - "Kenapa: Dua fitur yang berkorelasi sangat tinggi (misalnya hampir 1.0) membawa informasi yang nyaris sama sehingga bisa membingungkan model linear atau menambah beban komputasi."
  - "Bagaimana: Berikan DataFrame, pilih method ('pearson' untuk hubungan linear atau 'spearman' untuk hubungan rank/monoton), dan atur threshold (misalnya 0.8)."
notes: Korelasi menunjukkan asosiasi statistik, bukan jaminan hubungan sebab-akibat (causation).
---

```python
import numpy as np  # Mengimpor numpy untuk operasi nilai absolut dan segitiga matriks
import pandas as pd  # Mengimpor pandas untuk menghitung korelasi antar-kolom numerik


def high_correlation_pairs(  # Mendefinisikan fungsi pencari pasangan fitur dengan korelasi tinggi
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom numerik
    method: str = "pearson",  # Metode korelasi: 'pearson' atau 'spearman'
    threshold: float = 0.8,  # Ambang batas minimum nilai absolut korelasi (0.0 sampai 1.0)
) -> tuple[pd.DataFrame, pd.DataFrame]:  # Mengembalikan (matriks_korelasi, tabel_pasangan_korelasi_tinggi)
    num_df = df.select_dtypes(include="number")  # Memilih hanya kolom numerik untuk dihitung korelasinya
    corr = num_df.corr(method=method)  # Menghitung matriks korelasi persegi antar-kolom numerik
    pairs: list[dict] = []  # Menyiapkan list untuk menampung pasangan fitur yang melewati threshold
    cols = list(corr.columns)  # Mengambil daftar nama kolom numerik secara berurutan
    for i in range(len(cols)):  # Melakukan iterasi indeks baris pada matriks korelasi
        for j in range(i + 1, len(cols)):  # Memulai kolom dari i + 1 agar pasangan (A, B) dan (B, A) serta diagonal tidak terulang
            val = corr.iloc[i, j]  # Mengambil nilai korelasi pada posisi (i, j)
            if pd.notna(val) and abs(val) >= threshold:  # Memeriksa apakah nilai valid dan memenuhi batas korelasi absolut
                pairs.append({  # Mencatat pasangan fitur ke dalam daftar hasil
                    "feature_1": cols[i],  # Nama fitur pertama
                    "feature_2": cols[j],  # Nama fitur kedua
                    "correlation": round(float(val), 4),  # Nilai korelasi asli (bisa positif atau negatif)
                    "abs_correlation": round(float(abs(val)), 4),  # Besaran absolut korelasi untuk memudahkan pengurutan
                })  # Menutup dictionary pasangan fitur
    if not pairs:  # Jika tidak ada pasangan fitur yang melampaui threshold
        pairs_df = pd.DataFrame(columns=["feature_1", "feature_2", "correlation", "abs_correlation"])  # Mengembalikan tabel kosong berkolom standar
    else:  # Jika ada pasangan fitur yang memenuhi syarat
        pairs_df = pd.DataFrame(pairs).sort_values(by="abs_correlation", ascending=False).reset_index(drop=True)  # Mengurutkan dari korelasi terkuat
    return corr, pairs_df  # Mengembalikan matriks korelasi penuh dan tabel pasangan korelasi tinggi
```
