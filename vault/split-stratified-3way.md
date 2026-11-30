---
id: split-stratified-3way
title: Stratified Train / Val / Test Split
subtitle: Membagi dataset menjadi tiga bagian (train, validation, test) sambil menjaga proporsi tiap kelas target tetap seimbang.
type: helper
category: data-splitting-validation
stack: [python, pandas, scikit-learn]
tags: [split, stratify, train-test, leakage-free]
assumptions:
  - "Use-case: Dipakai sebelum melatih model machine learning agar ada data latih (train), data penyetelan model/hyperparameter (validation), dan data pengujian akhir (test)."
  - "Apa: Fungsi ini membagi DataFrame menjadi 3 subset terpisah dengan proporsi kelas target yang terjaga sesuai distribusi aslinya."
  - "Kenapa: Pembagian acak biasa bisa membuat satu kelas jarang muncul atau hilang di salah satu bagian, dan melakukan split di awal mencegah kebocoran data (data leakage)."
  - "Bagaimana: Kolom target harus bertipe diskret/kategorikal dengan minimal 2 sampel per kelas. Panggil fungsi ini sebelum melakukan fitting scaler, imputer, atau encoder."
---

```python
import pandas as pd  # Mengimpor pandas untuk manipulasi data tabular (DataFrame)
from sklearn.model_selection import train_test_split  # Mengimpor fungsi pembagi dataset dari scikit-learn


def split_stratified_3way(  # Mendefinisikan fungsi pembagi data menjadi train, validation, dan test
    df: pd.DataFrame,  # DataFrame input yang akan dibagi
    target_col: str,  # Nama kolom target/label yang dijadikan acuan stratifikasi
    test_size: float = 0.2,  # Proporsi data test dari keseluruhan dataset (default 20%)
    val_size: float = 0.2,  # Proporsi data validation dari keseluruhan dataset (default 20%)
    random_state: int = 42,  # Seed acak agar hasil pembagian konsisten saat dijalankan ulang
):  # Menutup daftar parameter fungsi
    train_val, test = train_test_split(  # Membagi dataset menjadi gabungan (train+val) dan test set
        df,  # Dataset sumber yang dipecah
        test_size=test_size,  # Menentukan ukuran porsi test
        stratify=df[target_col],  # Menjaga proporsi kelas pada kolom target tetap seimbang
        random_state=random_state,  # Mengunci keacakan agar reproducible
    )  # Menutup pemanggilan train_test_split pertama
    rel_val = val_size / (1.0 - test_size)  # Menghitung proporsi validation relatif terhadap sisa data train_val
    train, val = train_test_split(  # Membagi train_val menjadi data train akhir dan data validation
        train_val,  # Dataset sisa setelah test dipisahkan
        test_size=rel_val,  # Menggunakan proporsi relatif agar ukuran val sesuai target awal terhadap df
        stratify=train_val[target_col],  # Menjaga proporsi kelas tetap seimbang di train dan val
        random_state=random_state,  # Mengunci keacakan agar hasil konsisten
    )  # Menutup pemanggilan train_test_split kedua
    return train, val, test  # Mengembalikan ketiga DataFrame hasil pembagian secara berurutan
```
