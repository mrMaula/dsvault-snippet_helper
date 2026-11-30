---
id: cek-kardinalitas-nunique-dan-top-value-counts-proporsi-pada-kolom-kategorikal
title: Categorical Cardinality & Top Value Counts with Proportions
subtitle: Memeriksa jumlah nilai unik (kardinalitas) serta kategori teratas beserta persentasenya pada kolom kategorikal atau teks.
type: helper
category: exploratory-data-analysis
stack: [python, pandas]
tags: [eda, cardinality, value-counts, categorical, proportions]
assumptions:
  - "Use-case: Dipakai saat mengecek kolom kategori, status, label, atau ID sebelum melakukan encoding (seperti one-hot encoding) agar tidak memicu ledakan jumlah kolom."
  - "Apa: Fungsi ini menampilkan tabel frekuensi dan proporsi kategori teratas untuk satu kolom atau ringkasan kardinalitas (nunique) untuk seluruh kolom kategorikal."
  - "Kenapa: Kolom dengan kardinalitas sangat tinggi (misalnya ratusan ribu ID unik) tidak cocok di-one-hot encode langsung, dan kategori yang sangat jarang sering perlu digabung menjadi 'other'."
  - "Bagaimana: Panggil top_categories(df, col, top_n=10) untuk melihat distribusi nilai pada satu kolom tertentu, atau cardinality_overview(df) untuk membandingkan jumlah nilai unik antar-kolom."
notes: Parameter normalize pada value_counts menghitung proporsi relatif terhadap baris non-kosong (atau seluruh baris jika dropna=False).
---

```python
import pandas as pd  # Mengimpor pandas untuk menghitung frekuensi dan nilai unik kolom


def cardinality_overview(df: pd.DataFrame) -> pd.DataFrame:  # Mendefinisikan fungsi rekap kardinalitas seluruh kolom non-numerik
    cat_cols = df.select_dtypes(exclude="number").columns  # Mengambil daftar kolom non-numerik (object, string, category, bool)
    rows = []  # Menyiapkan list untuk menampung ringkasan per kolom
    for col in cat_cols:  # Melakukan iterasi pada setiap kolom kategorikal
        nunique = int(df[col].nunique(dropna=True))  # Menghitung jumlah nilai unik tanpa menyertakan nilai kosong
        top_val = df[col].mode(dropna=True)  # Mencari kategori yang paling sering muncul
        rows.append({  # Menambahkan baris ringkasan untuk kolom saat ini
            "column": col,  # Menyimpan nama kolom
            "dtype": str(df[col].dtype),  # Menyimpan tipe data kolom dalam bentuk teks
            "nunique": nunique,  # Menyimpan jumlah nilai unik
            "top_value": top_val.iloc[0] if len(top_val) > 0 else None,  # Menyimpan nilai terbanyak atau None jika kolom kosong semua
        })  # Menutup dictionary baris ringkasan
    if not rows:  # Jika tidak ada kolom kategorikal pada DataFrame
        return pd.DataFrame(columns=["column", "dtype", "nunique", "top_value"])  # Mengembalikan DataFrame kosong dengan struktur kolom tetap
    return pd.DataFrame(rows).sort_values(by="nunique", ascending=False).reset_index(drop=True)  # Mengurutkan dari kardinalitas tertinggi ke terendah


def top_categories(df: pd.DataFrame, col: str, top_n: int = 10) -> pd.DataFrame:  # Mendefinisikan fungsi frekuensi & proporsi kategori teratas
    counts = df[col].value_counts(dropna=False).head(top_n)  # Menghitung jumlah kemunculan tiap nilai lalu mengambil top_n teratas
    props = df[col].value_counts(dropna=False, normalize=True).head(top_n)  # Menghitung proporsi kemunculan (0.0 sampai 1.0) untuk top_n teratas
    return pd.DataFrame({  # Menyusun hasil hitungan dan persentase ke dalam DataFrame rapi
        "value": counts.index,  # Memasukkan nama kategori/nilai sebagai kolom 'value'
        "count": counts.values,  # Memasukkan jumlah baris per kategori
        "pct": (props.values * 100).round(2),  # Mengubah proporsi menjadi persentase dengan 2 angka desimal
    })  # Menutup pembuatan DataFrame hasil
```
