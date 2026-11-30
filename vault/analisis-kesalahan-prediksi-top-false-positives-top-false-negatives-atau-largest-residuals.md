---
id: analisis-kesalahan-prediksi-top-false-positives-false-negatives-atau-largest-residuals
title: Error Analysis (Top False Positives, False Negatives, or Largest Residuals)
subtitle: Mengambil sampel dengan kesalahan prediksi terbesar (false positive, false negative, atau selisih/residual terbesar) untuk dianalisis penyebabnya.
type: helper
category: model-evaluation-diagnostics
stack: [python, pandas, numpy]
tags: [error-analysis, false-positives, false-negatives, residuals, diagnostics]
assumptions:
  - "Use-case: Dipakai setelah evaluasi awal untuk melihat baris data mana yang paling sering atau paling parah salah diprediksi oleh model."
  - "Apa: Menyediakan top_classification_errors (untuk mengambil top false positive dan false negative pada kasus biner) serta top_regression_errors (untuk mengambil baris dengan residual absolut terbesar pada regresi)."
  - "Kenapa: Melihat baris dengan error terbesar sering mengungkap pola khusus—seperti kategori langka, nilai ekstrem, atau noise data—yang bisa diperbaiki lewat fitur atau pembersihan data tambahan."
  - "Bagaimana: Sertakan DataFrame fitur/identitas (df_context), label/target asli (y_true), prediksi (y_pred), dan atur top_n (default 10)."
notes: Pastikan urutan baris pada df_context, y_true, dan y_pred selaras satu sama lain sebelum memanggil fungsi ini.
---

```python
import numpy as np  # Mengimpor numpy untuk menghitung residual absolut pada kasus regresi
import pandas as pd  # Mengimpor pandas untuk menyusun dan mengurutkan tabel kesalahan prediksi


def top_classification_errors(  # Mendefinisikan fungsi pencari top False Positive dan False Negative pada klasifikasi biner
    df_context: pd.DataFrame,  # DataFrame berisi fitur atau kolom identitas baris untuk diinspeksi
    y_true,  # Label biner asli (0 atau 1)
    y_pred,  # Label prediksi biner model (0 atau 1)
    y_prob=None,  # Probabilitas kelas positif opsional untuk mengurutkan kesalahan paling yakin/ekstrem
    top_n: int = 10,  # Jumlah sampel teratas yang diambil untuk masing-masing jenis error
) -> dict[str, pd.DataFrame]:  # Mengembalikan dictionary berisi DataFrame 'false_positives' dan 'false_negatives'
    work = df_context.reset_index(drop=True).copy()  # Menyalin DataFrame konteks dan mereset indeks agar sejajar dengan array prediksi
    work["_y_true"] = np.asarray(y_true)  # Menambahkan kolom label asli ke DataFrame kerja
    work["_y_pred"] = np.asarray(y_pred)  # Menambahkan kolom label prediksi ke DataFrame kerja
    if y_prob is not None:  # Jika probabilitas kelas positif tersedia
        probs = np.asarray(y_prob, dtype=float)  # Mengonversi probabilitas ke array float
        work["_y_prob"] = probs[:, 1] if probs.ndim == 2 else probs  # Mengambil probabilitas kelas positif (1)
    fp_df = work[(work["_y_true"] == 0) & (work["_y_pred"] == 1)].copy()  # Menyaring kasus False Positive (asli 0, diprediksi 1)
    fn_df = work[(work["_y_true"] == 1) & (work["_y_pred"] == 0)].copy()  # Menyaring kasus False Negative (asli 1, diprediksi 0)
    if "_y_prob" in work.columns:  # Mengurutkan berdasarkan tingkat keyakinan probabilitas jika tersedia
        fp_df = fp_df.sort_values(by="_y_prob", ascending=False)  # FP dengan probabilitas tertinggi berada di paling atas
        fn_df = fn_df.sort_values(by="_y_prob", ascending=True)  # FN dengan probabilitas terendah berada di paling atas
    return {  # Mengembalikan top_n baris untuk masing-masing jenis kesalahan
        "false_positives": fp_df.head(top_n).reset_index(drop=True),  # Top False Positives
        "false_negatives": fn_df.head(top_n).reset_index(drop=True),  # Top False Negatives
    }  # Menutup dictionary hasil error analysis klasifikasi


def top_regression_errors(  # Mendefinisikan fungsi pencari baris dengan residual terbesar pada kasus regresi
    df_context: pd.DataFrame,  # DataFrame berisi fitur atau kolom identitas baris
    y_true,  # Nilai target kontinu asli
    y_pred,  # Nilai prediksi kontinu model
    top_n: int = 10,  # Jumlah baris dengan error absolut terbesar yang ingin ditampilkan
) -> pd.DataFrame:  # Mengembalikan DataFrame berisi top_n baris dengan residual terbesar
    work = df_context.reset_index(drop=True).copy()  # Menyalin DataFrame konteks dengan indeks berurutan dari 0
    y_t = np.asarray(y_true, dtype=float)  # Mengonversi nilai target asli menjadi array float
    y_p = np.asarray(y_pred, dtype=float)  # Mengonversi nilai prediksi menjadi array float
    work["_y_true"] = y_t  # Menyimpan nilai asli
    work["_y_pred"] = y_p  # Menyimpan nilai prediksi
    work["_residual"] = y_t - y_p  # Menghitung residual (selisih nilai asli dikurangi prediksi)
    work["_abs_error"] = np.abs(work["_residual"])  # Menghitung besar kesalahan absolut untuk pengurutan
    return work.sort_values(by="_abs_error", ascending=False).head(top_n).reset_index(drop=True)  # Mengembalikan top_n kesalahan terbesar
```
