---
id: polars-pandas-helper-agregasi-groupby-multi-metrik-agg-dengan-nama-kolom-rapi
title: Multi-Metric GroupBy Aggregation with Clean Column Names (Pandas & Polars)
subtitle: Melakukan agregasi multi-metrik per grup (sum, mean, count, min, max, median) dengan nama kolom hasil yang rapi dan mudah dibaca.
type: helper
category: feature-engineering-pipeline
stack: [python, pandas, polars]
tags: [groupby, aggregation, feature-engineering, pandas, polars, metrics]
assumptions:
  - "Use-case: Dipakai saat membuat fitur agregat per pelanggan, toko, wilayah, atau periode waktu (seperti total belanja, rata-rata nilai transaksi, dan jumlah order)."
  - "Apa: Menyediakan groupby_agg_pandas (menggunakan named aggregation pandas) dan groupby_agg_polars (menggunakan ekspresi agregasi Polars) dengan penamaan kolom output yang konsisten."
  - "Kenapa: Agregasi multi-kolom pada pandas sering menghasilkan MultiIndex yang merepotkan saat diakses; penamaan eksplisit membuat nama kolom langsung rata dan jelas."
  - "Bagaimana: Pada pandas, berikan df, daftar group_cols, dan kamus specs berbentuk {nama_kolom_hasil: (kolom_sumber, fungsi)}. Pada polars, berikan polars DataFrame, group_cols, dan specs berbentuk {nama_kolom_hasil: (kolom_sumber, fungsi)}."
notes: Fungsi agregasi yang didukung mencakup 'sum', 'mean', 'median', 'min', 'max', dan 'count'.
---

```python
import pandas as pd  # Mengimpor pandas untuk agregasi groupby pada pandas DataFrame


def groupby_agg_pandas(  # Mendefinisikan fungsi agregasi groupby multi-metrik dengan nama kolom rapi di pandas
    df: pd.DataFrame,  # DataFrame sumber yang akan dikelompokkan dan diagregasi
    group_cols: list[str],  # Daftar nama kolom kunci pengelompokan (misalnya ['customer_id'])
    specs: dict[str, tuple[str, str]],  # Pemetaan {nama_kolom_baru: (kolom_asal, nama_fungsi_agg)}
) -> pd.DataFrame:  # Mengembalikan DataFrame hasil agregasi dengan indeks sudah di-reset
    named_kwargs = {  # Menyusun argumen named aggregation yang diterima pd.NamedAgg / df.agg(**kwargs)
        out_col: pd.NamedAgg(column=src_col, aggfunc=func)  # Menghubungkan nama kolom output dengan kolom asal dan fungsi agregasi
        for out_col, (src_col, func) in specs.items()  # Melakukan iterasi pada setiap spesifikasi kolom hasil
    }  # Menutup dictionary named_kwargs
    grouped = df.groupby(group_cols, dropna=False).agg(**named_kwargs).reset_index()  # Menjalankan groupby + agg lalu mengembalikan group_cols sebagai kolom biasa
    return grouped  # Mengembalikan tabel fitur hasil agregasi


def groupby_agg_polars(  # Mendefinisikan fungsi agregasi groupby multi-metrik dengan nama kolom rapi di Polars
    df,  # Objek polars.DataFrame sumber
    group_cols: list[str],  # Daftar nama kolom kunci pengelompokan
    specs: dict[str, tuple[str, str]],  # Pemetaan {nama_kolom_baru: (kolom_asal, nama_fungsi_agg)}
):  # Mengembalikan polars.DataFrame hasil agregasi
    import polars as pl  # Mengimpor polars hanya ketika fungsi ini dipanggil
    exprs = []  # Menyiapkan list ekspresi agregasi Polars
    for out_col, (src_col, func) in specs.items():  # Melakukan iterasi pada setiap spesifikasi agregasi
        col_expr = pl.col(src_col)  # Membuat ekspresi kolom sumber di Polars
        fn = func.lower().strip()  # Menormalkan nama fungsi agregasi menjadi huruf kecil
        if fn == "sum":  # Jika fungsi agregasi adalah penjumlahan
            exprs.append(col_expr.sum().alias(out_col))  # Menambahkan ekspresi sum dan menamainya out_col
        elif fn == "mean":  # Jika fungsi agregasi adalah rata-rata
            exprs.append(col_expr.mean().alias(out_col))  # Menambahkan ekspresi mean dan menamainya out_col
        elif fn == "median":  # Jika fungsi agregasi adalah median
            exprs.append(col_expr.median().alias(out_col))  # Menambahkan ekspresi median dan menamainya out_col
        elif fn == "min":  # Jika fungsi agregasi adalah nilai minimum
            exprs.append(col_expr.min().alias(out_col))  # Menambahkan ekspresi min dan menamainya out_col
        elif fn == "max":  # Jika fungsi agregasi adalah nilai maksimum
            exprs.append(col_expr.max().alias(out_col))  # Menambahkan ekspresi max dan menamainya out_col
        elif fn == "count":  # Jika fungsi agregasi adalah jumlah baris/observasi
            exprs.append(col_expr.count().alias(out_col))  # Menambahkan ekspresi count dan menamainya out_col
        else:  # Jika nama fungsi agregasi tidak dikenali
            raise ValueError(f"Fungsi agregasi Polars tidak didukung: '{func}'")  # Melempar error jika fungsi di luar daftar
    return df.group_by(group_cols, maintain_order=True).agg(exprs)  # Menjalankan group_by dan mengembalikan hasil dengan urutan grup terjaga
```
