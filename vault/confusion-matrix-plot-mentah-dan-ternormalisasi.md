---
id: confusion-matrix-plot-mentah-dan-ternormalisasi
title: Raw & Normalized Confusion Matrix Plot
subtitle: Menampilkan confusion matrix dalam bentuk jumlah absolut (mentah) dan persentase ternormalisasi per baris kelas asli.
type: helper
category: data-visualization
stack: [python, matplotlib, scikit-learn]
tags: [visualization, confusion-matrix, evaluation, normalized, classification]
assumptions:
  - "Use-case: Dipakai saat mengevaluasi model klasifikasi ketika ingin melihat jumlah kasus aktual sekaligus proporsi recall/akurasi per kelas."
  - "Apa: Fungsi ini menampilkan confusion matrix mentah (count) atau ternormalisasi ('true', 'pred', atau 'all') menggunakan ConfusionMatrixDisplay dari scikit-learn."
  - "Kenapa: Pada data tidak seimbang, matriks jumlah mentah saja bisa membuat kesalahan pada kelas minoritas tampak kecil; normalisasi baris ('true') memperjelas seberapa besar proporsi tiap kelas yang berhasil ditebak."
  - "Bagaimana: Berikan y_true dan y_pred yang selaras, pilih normalize (None untuk jumlah mentah, atau 'true' untuk proporsi per kelas asli), serta display_labels opsional."
notes: Saat normalize='true', nilai pada tiap baris berjumlah 1.0 (100% dari sampel aktual pada kelas tersebut).
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk mengatur figur dan menampilkan plot
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix  # Mengimpor fungsi pembuat dan penampil confusion matrix


def plot_confusion_matrix_view(  # Mendefinisikan fungsi plot confusion matrix mentah atau ternormalisasi
    y_true,  # Label kelas asli (ground truth)
    y_pred,  # Label kelas hasil prediksi model
    normalize: str | None = None,  # Mode normalisasi: None (jumlah mentah), 'true', 'pred', atau 'all'
    display_labels=None,  # Label nama kelas opsional untuk sumbu X dan Y
    cmap: str = "Blues",  # Palet warna matplotlib untuk matriks
) -> None:  # Menampilkan plot secara langsung
    cm = confusion_matrix(y_true, y_pred, normalize=normalize)  # Menghitung confusion matrix sesuai mode normalisasi yang dipilih
    val_fmt = ".2f" if normalize is not None else "d"  # Memakai format desimal .2f jika ternormalisasi, atau integer 'd' jika jumlah mentah
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=display_labels)  # Membuat objek display confusion matrix
    fig, ax = plt.subplots(figsize=(5.5, 4.5))  # Membuat figur dan axes baru
    disp.plot(ax=ax, cmap=cmap, values_format=val_fmt, colorbar=True)  # Menggambar matriks beserta colorbar dan format angka yang sesuai
    suffix = f" (normalized={normalize})" if normalize else " (counts)"  # Menyusun keterangan mode pada judul grafik
    ax.set_title(f"Confusion Matrix{suffix}")  # Menetapkan judul grafik
    plt.tight_layout()  # Merapikan tata letak elemen plot
    plt.show()  # Menampilkan plot ke layar
```
