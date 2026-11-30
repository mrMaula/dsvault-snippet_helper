---
id: time-based-split-rolling-window-untuk-data-deret-waktu
title: Time-Based Split & Rolling Window for Time-Series Data
subtitle: Membagi data deret waktu berdasarkan urutan kronologis atau jendela waktu bergulir (rolling window) agar masa depan tidak bocor ke masa lalu.
type: helper
category: data-splitting-validation
stack: [python, pandas]
tags: [split, time-series, chronological, rolling-window, leakage-free]
assumptions:
  - "Use-case: Dipakai pada data berwaktu (seperti penjualan harian, harga saham, atau log metrik) ketika model dilatih memakai data masa lalu untuk memprediksi periode berikutnya."
  - "Apa: Menyediakan split_by_time (membagi berdasarkan cutoff tanggal atau proporsi waktu terurut) dan generate_rolling_windows (menghasilkan pasangan jendela train-test berurutan secara kronologis)."
  - "Kenapa: Mengacak baris data waktu secara acak membuat model berlatih memakai data masa depan untuk menebak masa lalu (look-ahead leakage), yang tidak realistis saat dipakai di produksi."
  - "Bagaimana: Masukkan DataFrame dan nama kolom waktu (time_col). Pada split_by_time, berikan cutoff (tanggal string/datetime) atau biarkan None untuk memotong otomatis berdasarkan test_ratio."
notes: Data otomatis diurutkan menaik (ascending) berdasarkan time_col sebelum pemotongan agar urutan kronologis selalu terjaga.
---

```python
import pandas as pd  # Mengimpor pandas untuk mengurutkan dan memotong data berdasarkan waktu


def split_by_time(  # Mendefinisikan fungsi pembagian data deret waktu secara kronologis
    df: pd.DataFrame,  # DataFrame input yang memuat kolom waktu
    time_col: str,  # Nama kolom tanggal atau timestamp
    cutoff: str | pd.Timestamp | None = None,  # Batas waktu pemisah train (< cutoff) dan test (>= cutoff); opsional
    test_ratio: float = 0.2,  # Proporsi baris/rentang waktu akhir untuk test jika cutoff tidak diisi
) -> tuple[pd.DataFrame, pd.DataFrame]:  # Mengembalikan (train_df, test_df) secara berurutan waktu
    sorted_df = df.copy()  # Menyalin DataFrame agar data asli tidak berubah
    sorted_df[time_col] = pd.to_datetime(sorted_df[time_col], errors="coerce")  # Memastikan kolom waktu bertipe datetime
    sorted_df = sorted_df.dropna(subset=[time_col]).sort_values(time_col).reset_index(drop=True)  # Membuang waktu tak valid lalu mengurutkan dari awal ke akhir
    if cutoff is not None:  # Jika batas waktu cutoff ditentukan secara eksplisit
        cutoff_ts = pd.to_datetime(cutoff)  # Mengonversi nilai cutoff menjadi Timestamp
        train_df = sorted_df[sorted_df[time_col] < cutoff_ts].copy()  # Mengambil seluruh baris sebelum waktu cutoff sebagai data latih
        test_df = sorted_df[sorted_df[time_col] >= cutoff_ts].copy()  # Mengambil seluruh baris mulai waktu cutoff ke atas sebagai data uji
    else:  # Jika cutoff tidak diisi, gunakan proporsi baris di bagian akhir sebagai test
        split_idx = int(len(sorted_df) * (1.0 - test_ratio))  # Menghitung indeks batas pemotongan berdasarkan test_ratio
        train_df = sorted_df.iloc[:split_idx].copy()  # Mengambil bagian awal data sebagai train_df
        test_df = sorted_df.iloc[split_idx:].copy()  # Mengambil bagian akhir data sebagai test_df
    return train_df, test_df  # Mengembalikan pasangan DataFrame train dan test yang berurutan waktu


def generate_rolling_windows(  # Mendefinisikan generator jendela latih dan uji bergulir untuk deret waktu
    df: pd.DataFrame,  # DataFrame input deret waktu
    time_col: str,  # Nama kolom waktu sebagai acuan urutan kronologis
    train_size: int,  # Jumlah baris pada setiap jendela train
    test_size: int,  # Jumlah baris pada setiap jendela test tepat setelah train
    step_size: int | None = None,  # Besaran pergeseran langkah antar-window (default sama dengan test_size)
):  # Menjadi generator yang menghasilkan tuple (train_window, test_window) satu per satu
    step = step_size or test_size  # Menetapkan langkah geser jendela sama dengan test_size jika tidak diatur
    sorted_df = df.copy()  # Menyalin DataFrame agar data asli tidak termodifikasi
    sorted_df[time_col] = pd.to_datetime(sorted_df[time_col], errors="coerce")  # Mengonversi kolom waktu ke tipe datetime
    sorted_df = sorted_df.dropna(subset=[time_col]).sort_values(time_col).reset_index(drop=True)  # Mengurutkan data secara kronologis
    max_start = len(sorted_df) - train_size - test_size  # Menghitung indeks awal terjauh yang masih muat untuk train dan test
    for start in range(0, max_start + 1, step):  # Menggeser titik awal jendela secara bertahap sesuai step
        train_end = start + train_size  # Menentukan batas akhir jendela train
        test_end = train_end + test_size  # Menentukan batas akhir jendela test
        yield sorted_df.iloc[start:train_end].copy(), sorted_df.iloc[train_end:test_end].copy()  # Mengirimkan pasangan window train dan test saat ini
```
