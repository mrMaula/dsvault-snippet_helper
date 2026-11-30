---
id: simpan-dataframe-ke-parquet-csv-sqlite-secara-aman-membuat-folder-tujuan-otomatis
title: Safe DataFrame Export to Parquet, CSV, or SQLite
subtitle: Menyimpan DataFrame ke file Parquet, CSV, atau tabel SQLite dengan membuat folder tujuan secara otomatis jika belum ada.
type: helper
category: data-loading-io
stack: [python, pandas, sqlite]
tags: [io, save, export, parquet, csv, sqlite, mkdir]
assumptions:
  - "Use-case: Dipakai di akhir proses pembersihan data (preprocessing) atau feature engineering untuk menyimpan dataset bersih ke disk."
  - "Apa: Fungsi ini membuat direktori induk secara otomatis bila belum tersedia, lalu menyimpan DataFrame ke format .parquet, .csv, atau database .sqlite/.db."
  - "Kenapa: Menghindari error FileNotFoundError saat menyimpan ke folder output baru (misalnya data/processed/hasil.parquet) dan menjaga indeks baris agar tidak ikut tersimpan sebagai kolom tambahan."
  - "Bagaimana: Masukkan DataFrame yang sudah valid beserta jalur file tujuan. Jika menyimpan ke SQLite, tentukan nama tabel melalui parameter table_name."
notes: Mode default SQLite menggunakan if_exists='replace' agar penyimpanan ulang tidak gagal karena tabel sudah ada.
---

```python
import sqlite3  # Mengimpor modul bawaan Python untuk koneksi ke database SQLite
from pathlib import Path  # Mengimpor Path untuk mengelola struktur folder dan file
import pandas as pd  # Mengimpor pandas untuk mengekspor DataFrame


def save_dataframe(  # Mendefinisikan fungsi penyimpanan DataFrame lintas format
    df: pd.DataFrame,  # DataFrame yang akan disimpan ke penyimpanan lokal
    output_path: str | Path,  # Lokasi berkas tujuan lengkap dengan nama dan ekstensinya
    table_name: str = "dataset",  # Nama tabel target jika menyimpan ke database SQLite
) -> Path:  # Mengembalikan objek Path dari berkas yang berhasil disimpan
    path = Path(output_path)  # Mengubah jalur tujuan menjadi objek Path
    path.parent.mkdir(parents=True, exist_ok=True)  # Membuat seluruh folder induk secara otomatis jika belum ada
    ext = path.suffix.lower()  # Mengambil ekstensi file tujuan dalam huruf kecil
    if ext == ".parquet":  # Jika tujuan adalah berkas Parquet
        df.to_parquet(path, index=False)  # Menyimpan DataFrame ke Parquet tanpa menyertakan kolom indeks
    elif ext == ".csv":  # Jika tujuan adalah berkas CSV
        df.to_csv(path, index=False, encoding="utf-8")  # Menyimpan DataFrame ke CSV ber-encoding UTF-8 tanpa indeks
    elif ext in {".sqlite", ".db"}:  # Jika tujuan adalah berkas database SQLite
        with sqlite3.connect(path) as conn:  # Membuka koneksi SQLite yang otomatis tertutup setelah selesai
            df.to_sql(table_name, conn, if_exists="replace", index=False)  # Menulis DataFrame ke tabel SQLite dan menimpa jika sudah ada
    else:  # Jika ekstensi file tujuan tidak didukung
        raise ValueError(f"Ekstensi output tidak didukung: {ext}")  # Menampilkan pesan kesalahan format tidak valid
    return path  # Mengembalikan jalur berkas yang baru saja disimpan
```
