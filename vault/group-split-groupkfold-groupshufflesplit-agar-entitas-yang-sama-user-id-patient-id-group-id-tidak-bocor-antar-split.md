---
id: group-split-groupkfold-group-shufflesplit-agar-entitas-yang-sama-user-id-patient-id-group-id-tidak-bocor-antar-split
title: Group Split (GroupKFold / GroupShuffleSplit) to Prevent Entity Leakage
subtitle: Membagi data berdasarkan kelompok entitas (seperti user_id atau patient_id) agar baris milik entitas yang sama tidak muncul di train dan test sekaligus.
type: helper
category: data-splitting-validation
stack: [python, pandas, scikit-learn]
tags:
  [split, group-split, groupkfold, groupshufflesplit, leakage-free, entities]
assumptions:
  - "Use-case: Dipakai saat satu pengguna, pasien, perangkat, atau transaksi memiliki banyak baris data sehingga model harus diuji pada entitas baru yang belum pernah dilihat saat training."
  - "Apa: Fungsi ini membagi DataFrame menjadi train_df dan test_df berdasarkan group_col menggunakan GroupShuffleSplit agar seluruh baris dari satu entitas berada di sisi yang sama."
  - "Kenapa: Jika data satu user/pasien terpecah ke train dan test, model bisa 'menghafal' pola individu tersebut sehingga skor validasi terlihat terlalu tinggi dibanding performa di dunia nyata."
  - "Bagaimana: Masukkan DataFrame dan nama kolom pengelompok (group_col), lalu atur test_size dan random_state. Pastikan jumlah grup unik lebih besar dari 1."
notes: Jika membutuhkan validasi silang berbasis grup di seluruh fold, gunakan sklearn.model_selection.GroupKFold dengan parameter groups=df[group_col].
---

```python
import pandas as pd  # Mengimpor pandas untuk manipulasi DataFrame
from sklearn.model_selection import GroupShuffleSplit  # Mengimpor GroupShuffleSplit untuk membagi data tanpa memecah grup entitas


def split_by_group(  # Mendefinisikan fungsi pembagi data berbasis grup entitas
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom pengelompok
    group_col: str,  # Nama kolom entitas/grup (misalnya 'user_id', 'patient_id', atau 'group_id')
    test_size: float = 0.2,  # Target proporsi grup/baris untuk porsi uji (default 0.2)
    random_state: int = 42,  # Seed acak agar pemilihan grup konsisten antar-eksekusi
) -> tuple[pd.DataFrame, pd.DataFrame]:  # Mengembalikan (train_df, test_df) tanpa irisan nilai group_col
    splitter = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=random_state)  # Membuat objek pembagi berbasis grup dengan 1 kali split
    train_idx, test_idx = next(splitter.split(df, groups=df[group_col]))  # Mengambil indeks baris untuk train dan test berdasarkan kelompok entitas
    train_df = df.iloc[train_idx].copy()  # Menyusun DataFrame train dari indeks terpilih
    test_df = df.iloc[test_idx].copy()  # Menyusun DataFrame test dari indeks terpilih
    return train_df, test_df  # Mengembalikan DataFrame train dan test yang saling lepas berdasarkan grup
```
