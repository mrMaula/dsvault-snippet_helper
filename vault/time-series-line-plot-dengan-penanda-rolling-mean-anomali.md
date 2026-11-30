---
id: time-series-line-plot-dengan-penanda-rolling-mean-anomali
title: Time-Series Line Plot with Rolling Mean & Anomaly Markers
subtitle: Menampilkan grafik garis deret waktu lengkap dengan garis rata-rata bergerak (rolling mean) dan penanda titik anomali berbasis deviasi standar.
type: helper
category: data-visualization
stack: [python, matplotlib, numpy, pandas]
tags: [visualization, time-series, rolling-mean, anomaly, line-plot]
assumptions:
  - "Use-case: Dipakai saat memantau tren deret waktu (seperti penjualan harian, trafik, atau metrik sensor) sekaligus menyoroti lonjakan/penurunan yang menyimpang dari tren lokal."
  - "Apa: Fungsi ini mengurutkan data berdasarkan waktu, menghitung rolling mean dan rolling std dalam jendela window, lalu menggambar kurva utama, rolling mean, dan titik merah untuk observasi di luar batas z-score."
  - "Kenapa: Melihat deret waktu mentah saja sering menyembunyikan pergeseran tren jangka menengah maupun titik anomali lokal yang menyimpang tajam dari rata-rata sekitarnya."
  - "Bagaimana: Berikan DataFrame, nama kolom waktu (time_col), nama kolom nilai numerik (value_col), ukuran jendela rolling (window), dan ambang batas anomali (z_thresh, default 2.5)."
notes: Observasi ditandai sebagai anomali jika selisih absolut terhadap rolling mean melebihi z_thresh dikali rolling std.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk menggambar grafik deret waktu dan menampilkan plot
import numpy as np  # Mengimpor numpy untuk operasi nilai absolut saat mendeteksi anomali
import pandas as pd  # Mengimpor pandas untuk mengurutkan waktu dan menghitung rolling statistik


def plot_timeseries_with_anomalies(  # Mendefinisikan fungsi plot deret waktu dengan rolling mean dan penanda anomali
    df: pd.DataFrame,  # DataFrame input yang memuat kolom waktu dan nilai numerik
    time_col: str,  # Nama kolom tanggal atau timestamp
    value_col: str,  # Nama kolom nilai numerik yang ingin diplot
    window: int = 7,  # Ukuran jendela rolling mean dan rolling std (default 7 periode)
    z_thresh: float = 2.5,  # Ambang batas penyimpangan (dalam satuan rolling std) untuk menandai anomali
    title: str | None = None,  # Judul grafik opsional
) -> None:  # Menampilkan grafik secara langsung
    work = pd.DataFrame({  # Menyusun DataFrame kerja berisi waktu dan nilai numerik yang sudah dibersihkan
        "_t": pd.to_datetime(df[time_col], errors="coerce"),  # Mengonversi kolom waktu ke tipe datetime
        "_v": pd.to_numeric(df[value_col], errors="coerce"),  # Mengonversi kolom nilai ke tipe numerik
    }).dropna().sort_values("_t").reset_index(drop=True)  # Menghapus baris kosong/tidak valid lalu mengurutkan secara kronologis
    roll_mean = work["_v"].rolling(window=window, min_periods=1).mean()  # Menghitung rata-rata bergerak (rolling mean) dengan panjang jendela window
    roll_std = work["_v"].rolling(window=window, min_periods=1).std().fillna(0.0)  # Menghitung standar deviasi bergerak dan mengisi std awal dengan 0.0
    is_anomaly = (roll_std > 0) & ((work["_v"] - roll_mean).abs() > z_thresh * roll_std)  # Menandai titik yang menyimpang lebih dari z_thresh * rolling_std
    fig, ax = plt.subplots(figsize=(9.5, 4.2))  # Membuat figur dan axes dengan ukuran lebar agar tren waktu terlihat jelas
    ax.plot(work["_t"], work["_v"], label=value_col, color="#2563eb", linewidth=1.6)  # Menggambar garis nilai utama deret waktu
    ax.plot(work["_t"], roll_mean, label=f"Rolling Mean ({window})", color="#f59e0b", linestyle="--", linewidth=1.5)  # Menggambar garis rata-rata bergerak
    if is_anomaly.any():  # Mengecek apakah ada titik anomali yang terdeteksi
        ax.scatter(  # Menggambar penanda titik anomali di atas grafik garis
            work.loc[is_anomaly, "_t"],  # Posisi waktu titik anomali pada sumbu X
            work.loc[is_anomaly, "_v"],  # Posisi nilai titik anomali pada sumbu Y
            color="#dc2626",  # Memberi warna merah mencolok pada titik anomali
            s=45,  # Mengatur ukuran titik penanda anomali
            zorder=5,  # Memastikan titik anomali digambar di lapisan paling atas
            label="Anomaly",  # Memberi label anomali pada legenda
        )  # Menutup pemanggilan scatter anomali
    ax.set_xlabel(time_col)  # Memberi label sumbu X
    ax.set_ylabel(value_col)  # Memberi label sumbu Y
    ax.set_title(title or f"{value_col} Over Time")  # Menetapkan judul grafik
    ax.legend()  # Menampilkan legenda kurva dan anomali
    plt.tight_layout()  # Merapikan tata letak dan rotasi label tanggal
    plt.show()  # Menampilkan plot ke layar
```
