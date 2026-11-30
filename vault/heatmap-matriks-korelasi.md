---
id: heatmap-matriks-korelasi
title: Correlation Matrix Heatmap
subtitle: Menampilkan heatmap korelasi antar-fitur numerik lengkap dengan nilai angka di tiap sel agar hubungan fitur mudah dibaca.
type: helper
category: data-visualization
stack: [python, matplotlib, seaborn, pandas]
tags: [visualization, heatmap, correlation, matrix, eda]
assumptions:
  - "Use-case: Dipakai saat menganalisis keterkaitan linear atau rank antar-variabel numerik serta mendeteksi fitur yang saling berkorelasi kuat sebelum pemodelan."
  - "Apa: Fungsi ini menghitung matriks korelasi ('pearson' atau 'spearman') pada kolom numerik lalu menggambarnya sebagai heatmap berwarna divergen (-1 sampai 1) dengan anotasi angka."
  - "Kenapa: Membaca tabel angka korelasi mentah sulit dilakukan saat jumlah kolom banyak; warna divergen langsung menyoroti korelasi positif kuat, negatif kuat, atau mendekati nol."
  - "Bagaimana: Masukkan DataFrame, pilih method ('pearson' atau 'spearman'), atur annot=True/False, dan sesuaikan figsize jika jumlah fitur cukup banyak."
notes: Rentang warna dikunci pada vmin=-1 dan vmax=1 agar skala warna korelasi tetap objektif dan konsisten antar-eksperimen.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk mengatur ukuran figur dan menampilkan plot
import pandas as pd  # Mengimpor pandas untuk menghitung matriks korelasi numerik
import seaborn as sns  # Mengimpor seaborn untuk menggambar heatmap korelasi


def plot_correlation_heatmap(  # Mendefinisikan fungsi pembuat heatmap matriks korelasi numerik
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom numerik
    method: str = "pearson",  # Metode korelasi: 'pearson' atau 'spearman'
    annot: bool = True,  # Menampilkan nilai numerik di dalam tiap kotak heatmap jika True
    figsize: tuple[float, float] = (8, 6),  # Ukuran figur (lebar, tinggi) dalam inci
    title: str | None = None,  # Judul grafik opsional
) -> None:  # Menampilkan plot secara langsung
    num_df = df.select_dtypes(include="number")  # Memilih hanya kolom numerik untuk dihitung korelasinya
    corr = num_df.corr(method=method)  # Menghitung matriks korelasi antar-kolom numerik
    fig, ax = plt.subplots(figsize=figsize)  # Membuat figur dan axes dengan ukuran yang ditentukan
    sns.heatmap(  # Menggambar heatmap dari matriks korelasi
        corr,  # Data matriks korelasi
        annot=annot,  # Menampilkan angka korelasi di tiap sel bila annot=True
        fmt=".2f",  # Memformat angka korelasi menjadi 2 angka desimal
        cmap="coolwarm",  # Memakai palet divergen biru-putih-merah untuk membedakan korelasi negatif dan positif
        vmin=-1.0,  # Menetapkan batas bawah skala warna korelasi pada -1.0
        vmax=1.0,  # Menetapkan batas atas skala warna korelasi pada +1.0
        square=True,  # Membuat tiap sel berbentuk persegi agar proporsional
        ax=ax,  # Menggambar heatmap pada axes yang sudah dibuat
    )  # Menutup pemanggilan sns.heatmap
    ax.set_title(title or f"Correlation Heatmap ({method.capitalize()})")  # Memberi judul pada grafik
    plt.tight_layout()  # Merapikan jarak label sumbu agar tidak terpotong
    plt.show()  # Menampilkan plot ke layar
```
