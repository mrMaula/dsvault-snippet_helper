---
id: baca-csv-excel-parquet-json-dengan-dtype-eksplisit-dan-parse-dates
title: Read Tabular Files with Explicit Dtypes & Date Parsing
subtitle: Membaca file CSV, Excel, Parquet, atau JSON sambil langsung menentukan tipe data kolom dan mem-parsing kolom tanggal secara konsisten.
type: helper
category: data-loading-io
stack: [python, pandas]
tags: [io, read, csv, excel, parquet, json, dtype, datetime]
assumptions:
  - "Use-case: Dipakai di baris paling awal skrip analisis saat memuat dataset dari berbagai format file ke dalam pandas DataFrame."
  - "Apa: Fungsi pembungkus (wrapper) yang memilih fungsi baca pandas sesuai ekstensi file, menerapkan tipe data kolom (dtypes) eksplisit, dan mengonversi kolom tanggal otomatis."
  - "Kenapa: Mencegah kode ID seperti '00123' berubah menjadi angka 123 (hilang angka nol di depan), menghemat memori, dan memastikan kolom tanggal langsung bertipe datetime64 bukan teks biasa."
  - "Bagaimana: Pastikan file sumber tersedia di path yang valid. Untuk format .parquet dan .xlsx, pastikan engine pendukung seperti pyarrow atau openpyxl sudah terpasang di lingkungan Python."
notes: Format Parquet sudah menyimpan skema tipe data bawaan, sehingga dtypes tetap dikonversi ulang setelah file dimuat untuk menjamin konsistensi.
---

```python
from pathlib import Path  # Mengimpor Path untuk membaca ekstensi file secara aman lintas sistem operasi
import pandas as pd  # Mengimpor pandas untuk membaca dan mengolah data tabel


def load_tabular(  # Mendefinisikan fungsi pembaca file tabular serbaguna
    file_path: str | Path,  # Lokasi file sumber dalam bentuk string atau objek Path
    dtypes: dict[str, str] | None = None,  # Kamus opsional berisi pasangan nama kolom dan tipe data target
    date_cols: list[str] | None = None,  # Daftar opsional nama kolom yang harus dikonversi menjadi tanggal
) -> pd.DataFrame:  # Menandakan fungsi mengembalikan objek pandas DataFrame
    path = Path(file_path)  # Mengonversi input jalur file menjadi objek Path
    ext = path.suffix.lower()  # Mengambil ekstensi file dan mengubahnya menjadi huruf kecil
    if ext == ".csv":  # Memeriksa apakah file berformat CSV
        df = pd.read_csv(path, dtype=dtypes, parse_dates=date_cols or False)  # Membaca CSV sambil menerapkan dtype dan parsing tanggal
    elif ext in {".xlsx", ".xls"}:  # Memeriksa apakah file berformat Excel
        df = pd.read_excel(path, dtype=dtypes, parse_dates=date_cols or False)  # Membaca Excel dengan skema dtype dan kolom tanggal
    elif ext == ".parquet":  # Memeriksa apakah file berformat Parquet
        df = pd.read_parquet(path)  # Membaca file Parquet yang sudah memiliki skema bawaan
        if dtypes:  # Mengecek apakah pengguna menyertakan penyesuaian tipe data tambahan
            df = df.astype(dtypes)  # Menerapkan konversi tipe data secara eksplisit
        for col in date_cols or []:  # Melakukan perulangan pada setiap nama kolom tanggal yang diminta
            df[col] = pd.to_datetime(df[col], errors="coerce")  # Mengonversi kolom menjadi datetime dan mengubah nilai tidak valid menjadi NaT
    elif ext == ".json":  # Memeriksa apakah file berformat JSON
        df = pd.read_json(path, dtype=dtypes or True, convert_dates=date_cols or False)  # Membaca JSON dengan pengaturan dtype dan tanggal
    else:  # Menangani kasus jika ekstensi file tidak dikenali
        raise ValueError(f"Format file tidak didukung: {ext}")  # Menghentikan proses dan memberi pesan error ekstensi yang jelas
    return df  # Mengembalikan DataFrame yang sudah siap dianalisis
```
