---
id: cek-ketidakseimbangan-distribusi-kelas-target-class-balance-rasio
title: Check Target Class Balance & Imbalance Ratio
subtitle: Memeriksa jumlah dan persentase tiap kelas pada kolom target klasifikasi beserta rasio kelas mayoritas terhadap minoritas.
type: helper
category: exploratory-data-analysis
stack: [python, pandas]
tags: [eda, class-balance, imbalance, target, classification]
assumptions:
  - "Use-case: Dipakai di awal proyek klasifikasi untuk melihat apakah jumlah data antar-kelas target seimbang atau timpang (imbalanced)."
  - "Apa: Fungsi ini menghitung jumlah baris dan persentase per kelas pada kolom target, lalu menghitung imbalance_ratio (jumlah kelas terbanyak dibagi jumlah kelas tersedikit)."
  - "Kenapa: Pada data yang sangat timpang, model bisa mendapat akurasi tinggi hanya dengan menebak kelas mayoritas, sehingga membutuhkan stratified split, metrik F1/PR-AUC, atau penyesuaian bobot kelas."
  - "Bagaimana: Masukkan DataFrame dan nama kolom target (target_col). Fungsi mengembalikan tabel distribusi per kelas beserta rasio ketidakseimbangan."
notes: Rasio mendekati 1.0 berarti seimbang; semakin besar angka rasionya, semakin timpang distribusi antar-kelas.
---

```python
import pandas as pd  # Mengimpor pandas untuk menghitung distribusi kelas target


def check_class_balance(df: pd.DataFrame, target_col: str) -> tuple[pd.DataFrame, float]:  # Mendefinisikan fungsi pengecek keseimbangan kelas target
    counts = df[target_col].value_counts(dropna=False)  # Menghitung jumlah baris pada setiap nilai/kelas di kolom target
    pcts = df[target_col].value_counts(dropna=False, normalize=True) * 100  # Menghitung persentase tiap kelas terhadap total data
    balance_df = pd.DataFrame({  # Menyusun tabel ringkasan distribusi kelas target
        "class": counts.index,  # Nama atau label kelas target
        "count": counts.values,  # Jumlah sampel per kelas
        "pct": pcts.round(2).values,  # Persentase sampel per kelas dengan 2 angka desimal
    })  # Menutup pembuatan tabel distribusi kelas
    non_zero = [int(c) for c in counts.values if c > 0]  # Mengambil hitungan kelas yang bernilai lebih dari 0 agar aman dari pembagian nol
    imbalance_ratio = round(max(non_zero) / min(non_zero), 2) if len(non_zero) >= 2 else 1.0  # Menghitung rasio mayoritas dibanding minoritas
    return balance_df, imbalance_ratio  # Mengembalikan tabel distribusi kelas dan nilai rasio ketidakseimbangan
```
