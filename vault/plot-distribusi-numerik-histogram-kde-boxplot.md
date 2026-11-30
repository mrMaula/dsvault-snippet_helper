---
id: plot-distribusi-numerik-histogram-kde-boxplot
title: Numeric Distribution Plot (Histogram + KDE / Boxplot)
subtitle: Menampilkan distribusi nilai fitur numerik menggunakan histogram + kurva KDE serta boxplot secara berdampingan untuk melihat sebaran dan outlier.
type: helper
category: data-visualization
stack: [python, matplotlib, seaborn]
tags: [visualization, distribution, histogram, kde, boxplot, numeric]
assumptions:
  - "Use-case: Dipakai saat eksplorasi data atau presentasi hasil EDA untuk melihat bentuk distribusi, pemusatan data, skewness, dan keberadaan outlier pada kolom numerik."
  - "Apa: Fungsi ini membuat figur 2 panel: bagian atas menampilkan boxplot untuk melihat median/kuartil/outlier, dan bagian bawah menampilkan histogram beserta kurva estimasi kepadatan (KDE)."
  - "Kenapa: Menggabungkan histogram/KDE dan boxplot memberi informasi visual yang saling melengkapi—bentuk puncak/ekor distribusi serta batas kuartil dan titik ekstrem."
  - "Bagaimana: Berikan DataFrame dan nama kolom numerik (col), lalu atur bins atau judul opsional (title)."
notes: Nilai kosong (NaN) pada kolom target otomatis diabaikan saat menggambar histogram dan boxplot.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk membuat layout figur dan menampilkan plot
import pandas as pd  # Mengimpor pandas untuk memastikan data kolom numerik bersih sebelum diplot
import seaborn as sns  # Mengimpor seaborn untuk menggambar histogram + KDE dan boxplot dengan rapi


def plot_numeric_distribution(  # Mendefinisikan fungsi visualisasi distribusi kolom numerik (boxplot + histogram/KDE)
    df: pd.DataFrame,  # DataFrame sumber yang memiliki kolom numerik
    col: str,  # Nama kolom numerik yang ingin divisualisasikan
    bins: int = 30,  # Jumlah bin histogram (default 30)
    title: str | None = None,  # Judul utama grafik opsional; jika None akan memakai nama kolom
) -> None:  # Menampilkan plot langsung dan tidak mengembalikan nilai
    series = pd.to_numeric(df[col], errors="coerce").dropna()  # Mengonversi kolom ke numerik dan membuang nilai kosong agar plot tidak error
    fig, (ax_box, ax_hist) = plt.subplots(  # Membuat figur dengan 2 subplot vertikal (atas untuk boxplot, bawah untuk histogram+KDE)
        nrows=2,  # Jumlah baris subplot adalah 2
        ncols=1,  # Jumlah kolom subplot adalah 1
        sharex=True,  # Menyamakan skala sumbu X antara boxplot dan histogram
        gridspec_kw={"height_ratios": [1, 3]},  # Mengatur rasio tinggi subplot (boxplot lebih tipis dibanding histogram)
        figsize=(7, 5),  # Menentukan ukuran figur dalam inci (lebar 7, tinggi 5)
    )  # Menutup pembuatan subplots
    sns.boxplot(x=series, ax=ax_box, color="#60a5fa")  # Menggambar boxplot horizontal pada subplot atas
    ax_box.set_xlabel("")  # Menghapus label sumbu X pada subplot atas karena sudah dipakai bersama dengan subplot bawah
    ax_box.set_title(title or f"Distribution of {col}")  # Menetapkan judul grafik pada panel atas
    sns.histplot(series, bins=bins, kde=True, ax=ax_hist, color="#3b82f6")  # Menggambar histogram beserta kurva KDE pada subplot bawah
    ax_hist.set_xlabel(col)  # Memberi label nama kolom pada sumbu X
    ax_hist.set_ylabel("Count / Density")  # Memberi label pada sumbu Y
    plt.tight_layout()  # Merapikan jarak antar-elemen agar label dan judul tidak saling tumpang tindih
    plt.show()  # Menampilkan plot ke layar
```
