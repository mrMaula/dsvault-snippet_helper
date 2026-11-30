---
id: residual-plot-dan-actual-vs-predicted-scatter-plot-untuk-regresi
title: Actual vs Predicted Scatter & Residual Plot for Regression
subtitle: Menampilkan scatter plot nilai aktual vs prediksi beserta plot residual untuk mendiagnosis akurasi dan pola error pada model regresi.
type: helper
category: data-visualization
stack: [python, matplotlib, numpy]
tags: [visualization, regression, residuals, actual-vs-predicted, diagnostics]
assumptions:
  - "Use-case: Dipakai setelah mengevaluasi model regresi untuk memeriksa apakah prediksi sudah mendekati garis diagonal ideal dan apakah residual menyebar acak di sekitar nol."
  - "Apa: Fungsi ini membuat dua plot berdampingan: scatter plot y_true vs y_pred (dengan garis referensi diagonal y=x) dan scatter plot y_pred vs residual (y_true - y_pred) dengan garis nol."
  - "Kenapa: Residual yang membentuk pola tertentu (seperti pola corong/heteroskedastisitas atau lengkungan) menandakan model masih melewatkan pola non-linear atau varians error berubah sesuai skala prediksi."
  - "Bagaimana: Berikan y_true dan y_pred berupa array/Series numerik dengan panjang sama dan tanpa NaN."
notes: Residual dihitung sebagai y_true dikurangi y_pred; nilai positif berarti prediksi lebih rendah dari nilai aktual.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk membuat plot diagnostik regresi dan menampilkannya
import numpy as np  # Mengimpor numpy untuk operasi array numerik dan perhitungan residual


def plot_regression_diagnostics(y_true, y_pred) -> None:  # Mendefinisikan fungsi plot Actual vs Predicted dan Residual plot
    y_t = np.asarray(y_true, dtype=float)  # Mengonversi target asli menjadi array float
    y_p = np.asarray(y_pred, dtype=float)  # Mengonversi nilai prediksi menjadi array float
    residuals = y_t - y_p  # Menghitung selisih error (residual) antara nilai aktual dan prediksi
    min_val = float(min(np.min(y_t), np.min(y_p)))  # Menentukan batas minimum untuk garis diagonal ideal y = x
    max_val = float(max(np.max(y_t), np.max(y_p)))  # Menentukan batas maksimum untuk garis diagonal ideal y = x
    fig, (ax_act, ax_res) = plt.subplots(1, 2, figsize=(10.5, 4.2))  # Membuat figur 2 kolom: kiri Actual vs Predicted, kanan Residual plot
    ax_act.scatter(y_p, y_t, alpha=0.5, color="#3b82f6", edgecolors="none")  # Menggambar titik (prediksi, aktual) dengan transparansi agar kepadatan terlihat
    ax_act.plot([min_val, max_val], [min_val, max_val], linestyle="--", color="#ef4444", label="Ideal (y = x)")  # Menggambar garis acuan prediksi sempurna
    ax_act.set_xlabel("Predicted")  # Memberi label sumbu X sebagai nilai prediksi
    ax_act.set_ylabel("Actual")  # Memberi label sumbu Y sebagai nilai aktual
    ax_act.set_title("Actual vs Predicted")  # Memberi judul subplot kiri
    ax_act.legend()  # Menampilkan legenda garis ideal
    ax_res.scatter(y_p, residuals, alpha=0.5, color="#8b5cf6", edgecolors="none")  # Menggambar titik (prediksi, residual) untuk mengecek pola error
    ax_res.axhline(0.0, linestyle="--", color="#ef4444", label="Zero Residual")  # Menggambar garis horizontal pada residual = 0 sebagai patokan
    ax_res.set_xlabel("Predicted")  # Memberi label sumbu X sebagai nilai prediksi
    ax_res.set_ylabel("Residual (Actual - Predicted)")  # Memberi label sumbu Y sebagai nilai residual
    ax_res.set_title("Residual Plot")  # Memberi judul subplot kanan
    ax_res.legend()  # Menampilkan legenda garis nol
    plt.tight_layout()  # Merapikan jarak antar-subplot agar tidak terpotong
    plt.show()  # Menampilkan plot ke layar
```
