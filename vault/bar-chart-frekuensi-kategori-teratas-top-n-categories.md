---
id: bar-chart-frekuensi-kategori-teratas-top-n-categories
title: Top-N Categories Frequency Bar Chart
subtitle: Menampilkan bar chart horizontal dari N kategori yang paling sering muncul pada kolom kategorikal beserta jumlah barisnya.
type: helper
category: data-visualization
stack: [python, matplotlib, pandas]
tags: [visualization, bar-chart, categorical, frequency, top-n]
assumptions:
  - "Use-case: Dipakai saat mengeksplorasi kolom kategori dengan banyak nilai unik (seperti kota, produk, atau kanal) agar fokus pada kategori paling dominan."
  - "Apa: Fungsi ini menghitung frekuensi top_n kategori teratas lalu menggambar bar chart horizontal lengkap dengan label angka di ujung tiap batang."
  - "Kenapa: Bar chart horizontal membuat label teks kategori panjang lebih mudah dibaca daripada sumbu X vertikal yang sering berdempetan."
  - "Bagaimana: Berikan DataFrame dan nama kolom kategori (col), atur top_n (default 10), dan isi title opsional bila diperlukan."
notes: Baris diurutkan dari frekuensi tertinggi di bagian atas ke terendah di bawah agar pola dominasi langsung terlihat.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk menggambar dan menampilkan bar chart
import pandas as pd  # Mengimpor pandas untuk menghitung frekuensi kategori


def plot_top_categories(  # Mendefinisikan fungsi bar chart horizontal untuk top-N kategori teratas
    df: pd.DataFrame,  # DataFrame input yang berisi kolom kategorikal
    col: str,  # Nama kolom kategorikal yang ingin dihitung frekuensinya
    top_n: int = 10,  # Jumlah kategori terbanyak yang ditampilkan (default 10)
    title: str | None = None,  # Judul grafik opsional
) -> None:  # Menampilkan grafik secara langsung
    counts = df[col].fillna("(Missing)").value_counts().head(top_n)  # Menandai NaN sebagai '(Missing)', menghitung frekuensi, lalu mengambil top_n teratas
    counts = counts.iloc[::-1]  # Membalik urutan agar nilai terbesar berada di baris paling atas pada plot horizontal
    fig, ax = plt.subplots(figsize=(7, max(3.5, 0.45 * len(counts))))  # Menyesuaikan tinggi figur secara proporsional terhadap jumlah kategori
    bars = ax.barh(counts.index.astype(str), counts.values, color="#38bdf8")  # Menggambar bar chart horizontal dengan warna biru muda
    ax.set_xlabel("Count")  # Memberi label jumlah kemunculan pada sumbu X
    ax.set_ylabel(col)  # Memberi label nama kolom kategori pada sumbu Y
    ax.set_title(title or f"Top {len(counts)} {col}")  # Menetapkan judul grafik
    ax.bar_label(bars, padding=4)  # Menambahkan angka jumlah tepat di sebelah kanan ujung setiap batang
    plt.tight_layout()  # Merapikan margin dan tata letak plot
    plt.show()  # Menampilkan plot ke layar
```
