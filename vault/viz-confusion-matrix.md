---
id: viz-confusion-matrix
title: Confusion Matrix Plot with Matplotlib
subtitle: Menampilkan grafik confusion matrix untuk melihat jumlah prediksi benar dan salah per kelas secara visual.
type: snippet
category: data-visualization
stack: [python, scikit-learn, matplotlib]
tags: [confusion-matrix, plot, evaluation, matplotlib]
assumptions:
  - "Use-case: Dipakai saat mengevaluasi hasil model klasifikasi secara visual untuk melihat pola kesalahan prediksi antar-kelas."
  - "Apa: Snippet ini menghitung matriks kebingungan (confusion matrix) dari label asli dan prediksi, lalu menampilkannya sebagai plot matriks berwarna dengan Matplotlib."
  - "Kenapa: Angka metrik ringkas tidak menunjukkan kelas mana yang sering tertukar dengan kelas lain; visualisasi matriks membantu menemukan kesalahan spesifik model."
  - "Bagaimana: Pastikan y_true dan y_pred sudah ada di memori serta selaras indeks/urutannya. matplotlib dan scikit-learn harus sudah terpasang di lingkungan Python."
---

```python
import matplotlib.pyplot as plt  # Mengimpor modul plotting dari matplotlib untuk menampilkan grafik
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix  # Mengimpor fungsi pembuat dan penampil confusion matrix

cm = confusion_matrix(y_true, y_pred)  # Menghitung matriks jumlah prediksi benar dan salah antar-kelas
disp = ConfusionMatrixDisplay(confusion_matrix=cm)  # Membungkus confusion matrix ke objek display siap plot
fig, ax = plt.subplots(figsize=(5, 4))  # Membuat figure dan axes baru dengan ukuran 5x4 inci
disp.plot(ax=ax, cmap="Blues", colorbar=False)  # Menggambar confusion matrix pada axes dengan palet biru tanpa colorbar
ax.set_title("Confusion Matrix")  # Memberi judul pada grafik
plt.tight_layout()  # Merapikan jarak elemen plot agar label tidak terpotong
plt.show()  # Menampilkan jendela/output grafik confusion matrix
```
