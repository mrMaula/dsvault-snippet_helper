---
id: ekstraksi-fitur-waktu-year-month-day-dayofweek-hour-is-weekend-dari-kolom-datetime
title: Extract Datetime Features (Year, Month, Day, DayOfWeek, Hour, IsWeekend)
subtitle: Memecah kolom tanggal/waktu menjadi fitur kalender seperti tahun, bulan, hari, hari dalam pekan, jam, dan penanda akhir pekan.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [datetime, feature-engineering, time-features, weekend, cleaning]
assumptions:
  - "Use-case: Dipakai pada data transaksi, log aktivitas, atau deret waktu ketika pola musiman harian, mingguan, bulanan, atau akhir pekan berpotensi berpengaruh."
  - "Apa: Fungsi ini memastikan kolom sumber bertipe datetime lalu menambahkan kolom turunan seperti <col>_year, <col>_month, <col>_day, <col>_dayofweek, <col>_hour, dan <col>_is_weekend."
  - "Kenapa: Model tabular standar tidak dapat membaca objek timestamp mentah secara langsung, sedangkan pola perilaku hari kerja vs akhir pekan sering kali berbeda."
  - "Bagaimana: Masukkan DataFrame dan nama kolom waktu (date_col). Pilih fitur mana saja yang ingin dibuat lewat parameter features; secara default hour disertakan jika kolom memiliki informasi jam."
notes: Pada pandas, dayofweek bernilai 0 untuk Senin hingga 6 untuk Minggu, sehingga hari ke-5 dan ke-6 dianggap akhir pekan (is_weekend).
---

```python
import pandas as pd  # Mengimpor pandas untuk mengolah kolom tanggal dan waktu


def extract_datetime_features(  # Mendefinisikan fungsi ekstraksi komponen fitur dari kolom datetime
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom waktu
    date_col: str,  # Nama kolom sumber tanggal atau timestamp
    features: tuple[str, ...] = ("year", "month", "day", "dayofweek", "hour", "is_weekend"),  # Daftar fitur waktu yang akan dibuat
    drop_original: bool = False,  # Menghapus kolom asli jika True; default False agar tetap tersimpan
) -> pd.DataFrame:  # Mengembalikan DataFrame baru yang sudah dilengkapi fitur waktu
    out = df.copy()  # Menyalin DataFrame agar data asli tidak berubah
    dt = pd.to_datetime(out[date_col], errors="coerce").dt  # Memastikan kolom bertipe datetime lalu mengambil aksesor .dt
    for feat in features:  # Melakukan iterasi pada setiap nama fitur yang diminta
        col_name = f"{date_col}_{feat}"  # Menyusun nama kolom baru dengan awalan nama kolom asli
        if feat == "year":  # Jika fitur yang diminta adalah tahun
            out[col_name] = dt.year  # Mengambil tahun (misalnya 2026)
        elif feat == "month":  # Jika fitur yang diminta adalah bulan
            out[col_name] = dt.month  # Mengambil bulan (1 sampai 12)
        elif feat == "day":  # Jika fitur yang diminta adalah tanggal dalam bulan
            out[col_name] = dt.day  # Mengambil tanggal (1 sampai 31)
        elif feat == "dayofweek":  # Jika fitur yang diminta adalah hari dalam seminggu
            out[col_name] = dt.dayofweek  # Mengambil indeks hari (0 = Senin, 6 = Minggu)
        elif feat == "hour":  # Jika fitur yang diminta adalah jam
            out[col_name] = dt.hour  # Mengambil jam (0 sampai 23)
        elif feat == "is_weekend":  # Jika fitur yang diminta adalah penanda akhir pekan
            out[col_name] = dt.dayofweek.isin([5, 6]).astype("int64")  # Menandai 1 jika Sabtu/Minggu dan 0 jika hari lainnya
        else:  # Menangani nama fitur yang tidak dikenal
            raise ValueError(f"Fitur waktu tidak didukung: '{feat}'")  # Memberi pesan error jika nama fitur tidak valid
    if drop_original:  # Memeriksa apakah kolom waktu asli diminta untuk dihapus
        out = out.drop(columns=[date_col])  # Menghapus kolom waktu sumber dari DataFrame hasil
    return out  # Mengembalikan DataFrame dengan kolom fitur waktu tambahan
```
