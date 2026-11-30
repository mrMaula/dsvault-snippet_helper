---
id: koneksi-cepat-ke-sqlite-duckdb-postgresql-dan-jalankan-kueri-sql-ke-dataframe
title: Query SQLite, DuckDB, or PostgreSQL into a DataFrame
subtitle: Menjalankan kueri SQL secara aman pada database SQLite, DuckDB, atau PostgreSQL dan langsung mengembalikan hasilnya sebagai DataFrame.
type: helper
category: data-loading-io
stack: [python, pandas, sql, sqlite, duckdb, postgresql]
tags: [io, sql, query, sqlite, duckdb, postgresql, database]
assumptions:
  - "Use-case: Dipakai saat mengambil data langsung dari database lokal (SQLite/DuckDB) atau server database (PostgreSQL) ke dalam skrip analisis Python."
  - "Apa: Fungsi ini membuka koneksi sesuai mesin database yang dipilih, mengeksekusi perintah SELECT (mendukung parameter aman), dan menutup koneksi otomatis setelah hasil menjadi DataFrame."
  - "Kenapa: Membungkus pembukaan dan penutupan koneksi dalam blok 'with' mencegah kebocoran koneksi database, sekaligus mempermudah perpindahan antar-database tanpa mengubah struktur skrip."
  - "Bagaimana: Untuk SQLite dan DuckDB, isi target dengan path file (atau ':memory:'). Untuk PostgreSQL, isi target dengan URI koneksi (contoh: 'postgresql://user:pass@localhost:5432/db') dan pastikan paket duckdb atau psycopg sudah terpasang bila digunakan."
notes: Gunakan parameter query (params) alih-alih f-string untuk menyisipkan nilai filter ke dalam SQL agar aman dari SQL injection.
---

```python
import sqlite3  # Mengimpor modul standar Python untuk koneksi SQLite
from typing import Any  # Mengimpor tipe Any untuk parameter kueri yang fleksibel
import pandas as pd  # Mengimpor pandas untuk membaca hasil kueri menjadi DataFrame


def query_to_df(  # Mendefinisikan fungsi eksekusi kueri SQL lintas mesin database
    query: str,  # Perintah SQL SELECT yang akan dijalankan
    engine: str = "sqlite",  # Jenis database: 'sqlite', 'duckdb', atau 'postgresql'
    target: str = ":memory:",  # Path file database (SQLite/DuckDB) atau URI koneksi (PostgreSQL)
    params: tuple[Any, ...] | dict[str, Any] | None = None,  # Parameter opsional untuk query terparameterisasi
) -> pd.DataFrame:  # Mengembalikan hasil kueri dalam bentuk pandas DataFrame
    kind = engine.lower().strip()  # Menyeragamkan nama engine menjadi huruf kecil tanpa spasi
    if kind == "sqlite":  # Menangani koneksi untuk database SQLite
        with sqlite3.connect(target) as conn:  # Membuka koneksi SQLite yang otomatis ditutup saat blok selesai
            return pd.read_sql_query(query, conn, params=params)  # Menjalankan kueri dan mengembalikannya sebagai DataFrame
    if kind == "duckdb":  # Menangani koneksi untuk database analitik DuckDB
        import duckdb  # Mengimpor duckdb hanya saat dibutuhkan agar tidak wajib terpasang jika tidak dipakai
        with duckdb.connect(target) as conn:  # Membuka koneksi ke berkas atau memori DuckDB
            return conn.execute(query, params or []).df()  # Mengeksekusi kueri SQL dan langsung mengonversi hasilnya ke DataFrame
    if kind in {"postgresql", "postgres"}:  # Menangani koneksi untuk database PostgreSQL
        import psycopg  # Mengimpor driver psycopg3 hanya ketika engine PostgreSQL dipilih
        with psycopg.connect(target) as conn:  # Membuka koneksi jaringan ke server PostgreSQL
            return pd.read_sql_query(query, conn, params=params)  # Mengambil hasil kueri ke dalam DataFrame
    raise ValueError(f"Engine database tidak dikenali: {engine}")  # Memberi pesan error jika pilihan engine di luar daftar
```
