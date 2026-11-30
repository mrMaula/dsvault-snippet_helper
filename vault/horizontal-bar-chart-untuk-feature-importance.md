---
id: horizontal-bar-chart-untuk-feature-importance
title: Horizontal Bar Chart for Feature Importance
subtitle: Menampilkan grafik batang horizontal untuk memvisualisasikan peringkat fitur paling berpengaruh berdasarkan nilai importance.
type: helper
category: data-visualization
stack: [python, matplotlib, pandas]
tags: [visualization, feature-importance, bar-chart, interpretability, modeling]
assumptions:
  - "Use-case: Dipakai setelah menghitung feature importance (bawaan model, permutation importance, atau SHAP mean |SHAP|) untuk menyajikan fitur paling dominan secara visual dalam laporan atau presentasi."
  - "Apa: Fungsi ini mengambil DataFrame berisi nama fitur dan skor importance, menyaring top_n teratas, lalu menggambar horizontal bar chart dengan skor tertinggi berada di bagian atas."
  - "Kenapa: Nama fitur sering kali cukup panjang sehingga bar chart horizontal lebih mudah dibaca dan membandingkan bobot antar-fitur jauh lebih cepat daripada tabel angka."
  - "Bagaimana: Berikan DataFrame hasil importance, nama kolom fitur (feature_col), nama kolom skor (importance_col), dan atur top_n (default 15)."
notes: Urutan batang dibalik (iloc[::-1]) sebelum digambar agar fitur dengan skor tertinggi muncul di baris teratas plot horizontal.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk membuat dan menampilkan horizontal bar chart
import pandas as pd  # Mengimpor pandas untuk mengurutkan dan membatasi jumlah fitur yang ditampilkan


def plot_feature_importance_barh(  # Mendefinisikan fungsi visualisasi feature importance dalam bentuk horizontal bar chart
    df_imp: pd.DataFrame,  # DataFrame yang memuat nama fitur dan nilai kepentingannya
    feature_col: str = "feature",  # Nama kolom berisi nama fitur pada df_imp
    importance_col: str = "importance",  # Nama kolom berisi skor importance pada df_imp
    top_n: int = 15,  # Jumlah fitur teratas yang akan ditampilkan pada grafik (default 15)
    title: str = "Top Feature Importance",  # Judul utama grafik
) -> None:  # Menampilkan grafik secara langsung
    ranked = (  # Menyusun urutan fitur dari skor terbesar ke terkecil lalu mengambil top_n teratas
        df_imp.sort_values(by=importance_col, ascending=False)  # Mengurutkan baris dari nilai importance tertinggi ke terendah
        .head(top_n)  # Mengambil top_n fitur paling berpengaruh
        .iloc[::-1]  # Membalik urutan agar nilai terbesar berada di bagian atas pada sumbu Y horizontal
    )  # Menutup proses pengurutan dan pemotongan top_n
    fig, ax = plt.subplots(figsize=(7.5, max(3.5, 0.4 * len(ranked))))  # Menyesuaikan tinggi figur dengan banyaknya fitur yang ditampilkan
    bars = ax.barh(ranked[feature_col].astype(str), ranked[importance_col].astype(float), color="#6366f1")  # Menggambar batang horizontal dengan warna ungu-biru
    ax.set_xlabel(importance_col)  # Memberi label nama metrik importance pada sumbu X
    ax.set_ylabel(feature_col)  # Memberi label sumbu Y
    ax.set_title(title)  # Menetapkan judul grafik
    ax.bar_label(bars, fmt="%.4f", padding=4)  # Menambahkan nilai skor terformat 4 desimal di ujung kanan tiap batang
    plt.tight_layout()  # Merapikan jarak margin dan label agar tidak terpotong
    plt.show()  # Menampilkan plot ke layar
```
