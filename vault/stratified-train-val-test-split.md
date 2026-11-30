---
id: stratified-train-val-test-split
title: Stratified Train / Validation / Test Split
subtitle: Memecah tabel data menjadi train, validation, dan test secara berstrata dengan penamaan variabel yang eksplisit.
type: helper
category: data-splitting-validation
stack: [python, scikit-learn, pandas]
tags: [split, imbalance, leakage-free]
assumptions:
  - "Use-case: Dipakai saat menyiapkan dataset klasifikasi untuk eksperimen terstruktur dengan pemisahan train, validation, dan test yang jelas."
  - "Apa: Fungsi ini memisahkan porsi test terlebih dahulu, lalu membagi sisanya menjadi train dan validation dengan menjaga distribusi kelas target."
  - "Kenapa: Memisahkan test set sejak awal menjaga evaluasi akhir tetap objektif, sementara stratifikasi mencegah ketimpangan komposisi kelas antar-split."
  - "Bagaimana: Kolom target harus bertipe diskret/kategorikal dengan minimal 2 sampel per kelas. Jalankan split ini sebelum fitting scaler atau encoder agar statistik data uji/validasi tidak bocor."
---

```python
import pandas as pd  # Mengimpor pandas untuk bekerja dengan struktur tabel DataFrame
from sklearn.model_selection import train_test_split  # Mengimpor train_test_split untuk membagi data


def split_stratified_df(  # Mendefinisikan fungsi pembagi DataFrame menjadi train_df, val_df, dan test_df
    df: pd.DataFrame,  # DataFrame utama yang ingin dibagi
    target_col: str,  # Nama kolom label/target untuk stratifikasi kelas
    test_size: float = 0.2,  # Proporsi data test terhadap total baris df (default 0.2)
    val_size: float = 0.2,  # Proporsi data validation terhadap total baris df (default 0.2)
    random_state: int = 42,  # Nilai seed untuk menjaga hasil split tetap sama antar-eksekusi
):  # Menutup deklarasi parameter fungsi
    train_val_df, test_df = train_test_split(  # Memisahkan test_df dari keseluruhan data df
        df,  # DataFrame awal
        test_size=test_size,  # Menetapkan porsi test_df
        stratify=df[target_col],  # Menyamakan proporsi label target pada hasil split
        random_state=random_state,  # Mengatur random seed
    )  # Menutup pemanggilan train_test_split pertama
    relative_val = val_size / (1.0 - test_size)  # Menyesuaikan rasio validation terhadap sisa baris di train_val_df
    train_df, val_df = train_test_split(  # Memecah train_val_df menjadi train_df dan val_df
        train_val_df,  # DataFrame gabungan sebelum dipisah menjadi train dan val
        test_size=relative_val,  # Proporsi val_df dihitung dari train_val_df
        stratify=train_val_df[target_col],  # Menjaga keseimbangan kelas target antara train_df dan val_df
        random_state=random_state,  # Mengatur random seed yang sama
    )  # Menutup pemanggilan train_test_split kedua
    return train_df, val_df, test_df  # Mengembalikan tuple berisi (train_df, val_df, test_df)
```
