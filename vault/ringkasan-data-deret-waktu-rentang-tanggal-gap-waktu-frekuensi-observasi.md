---
id: ringkasan-data-deret-waktu-rentang-tanggal-gap-waktu-frekuensi-observasi
title: Time-Series Overview (Date Range, Time Gaps, Observation Frequency)
subtitle: Merangkum rentang tanggal awal-akhir, selisih waktu antar-baris (gap), dan frekuensi kemunculan data deret waktu.
type: helper
category: exploratory-data-analysis
stack: [python, pandas]
tags: [eda, time-series, datetime, gaps, frequency]
assumptions:
  - "Use-case: Dipakai pada data deret waktu (seperti penjualan harian, log sensor, atau transaksi per jam) untuk memastikan urutan waktu rapi dan tidak ada jeda/bolong tanggal tak terduga."
  - "Apa: Fungsi ini memeriksa tanggal minimum dan maksimum, mendeteksi selisih waktu antar-baris berurutan (diff), serta menampilkan frekuensi selisih waktu yang paling sering muncul."
  - "Kenapa: Data deret waktu yang memiliki celah waktu kosong (missing timestamps) atau baris tidak terurut dapat merusak perhitungan rolling window, lag feature, maupun peramalan (forecasting)."
  - "Bagaimana: Masukkan DataFrame dan nama kolom tanggal/waktu (time_col). Jika data terdiri dari banyak entitas (seperti banyak toko atau sensor), isi group_col agar selisih waktu dihitung di dalam masing-masing entitas."
notes: Jika ada selisih waktu negatif setelah diurutkan, periksa apakah ada duplikasi timestamp atau masalah zona waktu.
---

```python
import pandas as pd  # Mengimpor pandas untuk mengolah urutan dan selisih waktu


def timeseries_overview(  # Mendefinisikan fungsi ringkasan kesehatan data deret waktu
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom waktu
    time_col: str,  # Nama kolom tanggal atau timestamp
    group_col: str | None = None,  # Kolom grup opsional (mis. 'store_id') jika deret waktu per entitas
) -> dict:  # Mengembalikan dictionary berisi ringkasan rentang waktu, gap, dan frekuensi
    ts = pd.to_datetime(df[time_col], errors="coerce")  # Mengonversi kolom waktu ke tipe datetime dengan aman
    work = pd.DataFrame({"_ts": ts})  # Membuat DataFrame kerja sementara berisi kolom timestamp
    if group_col is not None:  # Jika dianalisis per kelompok/entitas tertentu
        work["_grp"] = df[group_col]  # Menyertakan kolom grup ke DataFrame kerja
        work = work.dropna(subset=["_ts"]).sort_values(["_grp", "_ts"])  # Membuang waktu tidak valid lalu mengurutkan per grup dan waktu
        gaps = work.groupby("_grp")["_ts"].diff()  # Menghitung selisih waktu antar-baris berurutan di dalam tiap grup
    else:  # Jika dianalisis sebagai satu deret waktu tunggal
        work = work.dropna(subset=["_ts"]).sort_values("_ts")  # Membuang waktu tidak valid lalu mengurutkan secara kronologis
        gaps = work["_ts"].diff()  # Menghitung selisih waktu antar-baris berurutan
    valid_gaps = gaps.dropna()  # Mengambil selisih waktu yang valid (baris pertama tiap grup/seri akan bernilai NaT)
    freq_counts = valid_gaps.value_counts().head(5)  # Mengambil 5 selisih/frekuensi waktu yang paling sering muncul
    return {  # Menyusun dictionary ringkasan deret waktu
        "total_rows": int(len(df)),  # Jumlah total baris pada DataFrame awal
        "valid_timestamps": int(len(work)),  # Jumlah baris dengan timestamp valid
        "invalid_or_null_timestamps": int(ts.isna().sum()),  # Jumlah baris yang timestamp-nya kosong atau gagal di-parse
        "start_time": work["_ts"].min() if not work.empty else None,  # Waktu paling awal pada data
        "end_time": work["_ts"].max() if not work.empty else None,  # Waktu paling akhir pada data
        "most_common_gaps": {str(k): int(v) for k, v in freq_counts.items()},  # Frekuensi selisih waktu terbanyak dalam bentuk dictionary
        "max_gap": str(valid_gaps.max()) if not valid_gaps.empty else None,  # Selisih jeda waktu paling panjang yang ditemukan
    }  # Menutup dictionary ringkasan deret waktu
```
