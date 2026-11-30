---
id: eda-missing-summary
title: Missing Value & Dtype Summary Table
subtitle: Tabel ringkas untuk melihat data kosong, tipe data tiap kolom, dan jumlah nilai unik secara cepat.
type: helper
category: exploratory-data-analysis
stack: [python, pandas]
tags: [missing, null, dtype, audit, eda]
assumptions:
  - "Use-case: Dipakai di tahap awal eksplorasi data (EDA) saat baru membaca tabel data (misalnya CSV atau hasil kueri SQL) untuk memetakan kondisi tiap kolom."
  - "Apa: Fungsi ini membuat tabel rekapitulasi yang memuat tipe data, jumlah data kosong, persentase data kosong, dan jumlah nilai unik per kolom."
  - "Kenapa: Membantu mengetahui sejak awal kolom mana yang banyak bolongnya, salah tipe data (misalnya angka terbaca sebagai teks), atau punya variasi nilai yang aneh sebelum melakukan pembersihan atau modeling."
  - "Bagaimana: Input harus berupa pandas DataFrame yang sudah dimuat ke memori. Jika tabel kosong (0 baris), persentase missing otomatis bernilai 0.0 agar tidak memicu pembagian dengan nol."
notes: Urutkan berdasarkan jumlah missing terbanyak agar kolom bermasalah langsung terlihat.
---

```python
import pandas as pd  # Mengimpor library pandas untuk mengolah data berbentuk tabel (DataFrame)


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:  # Mendefinisikan fungsi dengan input DataFrame dan output DataFrame
    missing_count = df.isna().sum()  # Menghitung jumlah nilai kosong (NaN/None) di setiap kolom
    missing_pct = (missing_count / len(df) * 100).round(2) if len(df) > 0 else 0.0  # Menghitung persentase kosong (dibulatkan 2 desimal); aman jika DataFrame kosong
    summary = pd.DataFrame({  # Menyusun hasil perhitungan ke dalam DataFrame ringkasan baru
        "dtype": df.dtypes.astype(str),  # Menyimpan tipe data asli tiap kolom dalam bentuk teks
        "missing_count": missing_count,  # Memasukkan jumlah nilai kosong per kolom
        "missing_pct": missing_pct,  # Memasukkan persentase nilai kosong per kolom
        "nunique": df.nunique(dropna=True),  # Menghitung jumlah nilai unik per kolom tanpa menghitung nilai kosong
    })  # Menutup pembuatan DataFrame ringkasan
    return summary.sort_values(by="missing_count", ascending=False)  # Mengurutkan baris dari missing terbanyak ke paling sedikit lalu mengembalikannya
```
