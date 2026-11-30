---
id: columntransformer-siap-pakai-memisahkan-pipeline-numerik-dan-kategorikal
title: Ready-to-Use ColumnTransformer for Numeric & Categorical Columns
subtitle: Membuat preprocessor terpisah untuk kolom angka dan kolom kategori dalam satu ColumnTransformer agar rapi dan bebas kebocoran data.
type: helper
category: feature-engineering-pipeline
stack: [python, scikit-learn]
tags:
  [
    columntransformer,
    preprocessing,
    pipeline,
    numeric,
    categorical,
    scikit-learn,
  ]
assumptions:
  - "Use-case: Dipakai saat dataset memiliki campuran kolom numerik dan kategorikal yang membutuhkan perlakuan preprocessing berbeda (misalnya imputasi+scaling untuk angka dan imputasi+one-hot untuk kategori)."
  - "Apa: Fungsi ini menyusun ColumnTransformer dengan jalur numerik (SimpleImputer + StandardScaler/RobustScaler) dan jalur kategorikal (SimpleImputer + OneHotEncoder)."
  - "Kenapa: Memisahkan transformasi per tipe kolom mencegah scaler diterapkan pada data kategori atau one-hot encoder diterapkan pada data angka, sekaligus menjaga konsistensi saat memanggil transform() pada data baru."
  - "Bagaimana: Berikan daftar nama kolom numerik (num_cols) dan kolom kategorikal (cat_cols). Pilih scaler ('standard' atau 'robust') dan atur remainder ('drop' atau 'passthrough')."
notes: Menggunakan handle_unknown='ignore' pada OneHotEncoder agar kategori baru yang belum muncul saat fit tidak memicu error pada data validasi/uji.
---

```python
from sklearn.compose import ColumnTransformer  # Mengimpor ColumnTransformer untuk menggabungkan transformasi kolom berbeda
from sklearn.impute import SimpleImputer  # Mengimpor SimpleImputer untuk mengisi nilai kosong di dalam pipeline
from sklearn.pipeline import Pipeline  # Mengimpor Pipeline untuk menyusun langkah transformasi berurutan
from sklearn.preprocessing import OneHotEncoder, RobustScaler, StandardScaler  # Mengimpor encoder kategori dan scaler numerik


def build_preprocessor(  # Mendefinisikan fungsi pembuat ColumnTransformer untuk fitur numerik dan kategorikal
    num_cols: list[str],  # Daftar nama kolom bertipe numerik
    cat_cols: list[str],  # Daftar nama kolom bertipe kategorikal
    scaler: str = "standard",  # Jenis scaler kolom numerik: 'standard' atau 'robust'
    remainder: str = "drop",  # Perlakuan untuk kolom lain yang tidak masuk num_cols maupun cat_cols ('drop' atau 'passthrough')
) -> ColumnTransformer:  # Mengembalikan objek ColumnTransformer siap di-fit pada data train
    scaler_mode = scaler.lower().strip()  # Menormalkan nama scaler menjadi huruf kecil tanpa spasi
    if scaler_mode == "standard":  # Jika memilih StandardScaler (rata-rata 0, standar deviasi 1)
        num_scaler = StandardScaler()  # Membuat instance StandardScaler
    elif scaler_mode == "robust":  # Jika memilih RobustScaler (lebih tahan terhadap outlier memakai median & IQR)
        num_scaler = RobustScaler()  # Membuat instance RobustScaler
    else:  # Jika nama scaler tidak dikenali
        raise ValueError(f"Scaler tidak didukung: '{scaler}'")  # Menghentikan eksekusi dengan pesan error yang jelas
    num_pipe = Pipeline([  # Menyusun pipeline berurutan untuk kolom numerik
        ("imputer", SimpleImputer(strategy="median")),  # Mengisi nilai kosong numerik dengan median
        ("scaler", num_scaler),  # Menskalakan fitur numerik sesuai pilihan scaler
    ])  # Menutup pipeline numerik
    cat_pipe = Pipeline([  # Menyusun pipeline berurutan untuk kolom kategorikal
        ("imputer", SimpleImputer(strategy="most_frequent")),  # Mengisi nilai kosong kategori dengan nilai yang paling sering muncul
        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),  # Mengubah kategori menjadi kolom biner dan mengabaikan kategori tak dikenal saat transform
    ])  # Menutup pipeline kategorikal
    transformers = []  # Menyiapkan list tuple (nama, transformer, kolom) untuk ColumnTransformer
    if num_cols:  # Hanya menambahkan transformer numerik jika daftar kolom numerik tidak kosong
        transformers.append(("num", num_pipe, num_cols))  # Mendaftarkan pipeline numerik beserta daftar kolomnya
    if cat_cols:  # Hanya menambahkan transformer kategorikal jika daftar kolom kategorikal tidak kosong
        transformers.append(("cat", cat_pipe, cat_cols))  # Mendaftarkan pipeline kategorikal beserta daftar kolomnya
    return ColumnTransformer(transformers=transformers, remainder=remainder)  # Mengembalikan ColumnTransformer yang siap dipakai di model pipeline
```
