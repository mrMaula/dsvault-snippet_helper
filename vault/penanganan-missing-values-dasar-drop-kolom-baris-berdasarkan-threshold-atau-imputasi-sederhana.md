---
id: penanganan-missing-values-dasar-drop-kolom-baris-berdasarkan-threshold-atau-imputasi-sederhana
title: Basic Missing Value Handling (Drop by Threshold or Simple Imputation)
subtitle: Mengisi nilai kosong (missing) pada kolom numerik/kategorikal atau menghapus kolom/baris yang terlalu banyak bolongnya.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [missing, imputation, dropna, cleaning, preprocessing]
assumptions:
  - "Use-case: Dipakai setelah audit missing value saat menyiapkan DataFrame untuk eksplorasi lanjutan atau baseline modeling."
  - "Apa: Fungsi ini menghapus kolom/baris yang melebihi batas proporsi missing tertentu, lalu mengisi sisa nilai kosong dengan median/mean/konstan untuk numerik dan modus/konstan untuk kategorikal."
  - "Kenapa: Banyak algoritma dan fungsi agregasi gagal atau menghasilkan NaN jika ada nilai kosong, sementara membuang seluruh baris ber-missing bisa membuang terlalu banyak data."
  - "Bagaimana: Input berupa pandas DataFrame. Tentukan batas drop_col_thresh dan drop_row_thresh (0.0 sampai 1.0, artinya proporsi missing maksimal yang diizinkan) serta num_strategy ('median', 'mean', atau 'constant')."
notes: Jika ingin imputasi berbasis statistik train saja pada pipeline ML, gunakan SimpleImputer di dalam sklearn Pipeline agar bebas data leakage.
---

```python
import pandas as pd  # Mengimpor pandas untuk manipulasi data tabular


def handle_missing_basic(  # Mendefinisikan fungsi penanganan nilai kosong secara dasar
    df: pd.DataFrame,  # DataFrame input yang akan dibersihkan
    drop_col_thresh: float = 0.7,  # Batas proporsi missing maksimal per kolom sebelum kolom dihapus (default 70%)
    drop_row_thresh: float = 0.5,  # Batas proporsi missing maksimal per baris sebelum baris dihapus (default 50%)
    num_strategy: str = "median",  # Strategi pengisian nilai kosong kolom angka: 'median', 'mean', atau 'constant'
    fill_value: float | str = 0,  # Nilai pengganti bila memakai strategi 'constant' atau kolom kategori kosong semua
) -> pd.DataFrame:  # Mengembalikan DataFrame hasil pembersihan missing value
    out = df.copy()  # Menyalin DataFrame agar data asli tidak ikut berubah
    if len(out) > 0:  # Memastikan DataFrame tidak kosong sebelum menghitung proporsi missing
        max_col_na = int(len(out) * drop_col_thresh)  # Menghitung jumlah maksimal missing per kolom dari ambang proporsi
        keep_cols = [c for c in out.columns if out[c].isna().sum() <= max_col_na]  # Menyaring kolom yang jumlah missing-nya masih di bawah batas
        out = out[keep_cols]  # Memperbarui DataFrame hanya dengan kolom yang lolos batas
    if len(out.columns) > 0:  # Memastikan masih ada kolom tersisa sebelum memfilter baris
        max_row_na = int(len(out.columns) * drop_row_thresh)  # Menghitung jumlah maksimal missing per baris dari ambang proporsi
        out = out[out.isna().sum(axis=1) <= max_row_na].copy()  # Menghapus baris yang terlalu banyak nilai kosong lalu menyalinnya
    num_cols = out.select_dtypes(include="number").columns  # Mengambil daftar nama kolom bertipe numerik
    cat_cols = out.select_dtypes(exclude="number").columns  # Mengambil daftar nama kolom non-numerik (teks, kategori, dll.)
    for col in num_cols:  # Melakukan iterasi pada setiap kolom numerik
        if out[col].isna().any():  # Memeriksa apakah kolom numerik ini memiliki nilai kosong
            if num_strategy == "median":  # Jika memakai median sebagai nilai pengisi
                val = out[col].median()  # Menghitung nilai median kolom
            elif num_strategy == "mean":  # Jika memakai rata-rata sebagai nilai pengisi
                val = out[col].mean()  # Menghitung nilai rata-rata kolom
            elif num_strategy == "constant":  # Jika memakai nilai konstanta tetap
                val = fill_value  # Mengambil nilai konstanta dari parameter
            else:  # Jika nama strategi tidak dikenali
                raise ValueError(f"Strategi numerik tidak valid: {num_strategy}")  # Menghentikan proses dengan pesan error jelas
            out[col] = out[col].fillna(fill_value if pd.isna(val) else val)  # Mengisi NaN dengan nilai terpilih (fallback fill_value jika semua NaN)
    for col in cat_cols:  # Melakukan iterasi pada setiap kolom non-numerik
        if out[col].isna().any():  # Memeriksa apakah kolom ini mengandung nilai kosong
            mode_series = out[col].mode(dropna=True)  # Mencari nilai yang paling sering muncul (modus) tanpa menghitung NaN
            val = mode_series.iloc[0] if len(mode_series) > 0 else fill_value  # Memakai modus pertama jika ada, atau fill_value jika kosong semua
            out[col] = out[col].fillna(val)  # Mengisi nilai kosong pada kolom kategori
    return out  # Mengembalikan DataFrame yang sudah ditangani nilai kosongnya
```
