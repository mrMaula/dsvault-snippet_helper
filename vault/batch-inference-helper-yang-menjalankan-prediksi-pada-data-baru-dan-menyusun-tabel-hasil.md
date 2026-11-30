---
id: batch-inference-helper-yang-menjalankan-prediksi-pada-data-baru-dan-menyusun-tabel-hasil
title: Batch Inference Helper for New Data & Result Table Builder
subtitle: Menjalankan prediksi batch pada dataset baru menggunakan model atau pipeline terlatih lalu menyusun tabel hasil lengkap dengan probabilitas (jika tersedia).
type: helper
category: reproducibility-workflow
stack: [python, pandas, numpy]
tags: [inference, batch-prediction, scoring, deployment, pandas, workflow]
assumptions:
  - "Use-case: Dipakai saat menjalankan model/pipeline terlatih pada data batch baru (misalnya data harian, data batch pelanggan, atau test set tanpa label) untuk menghasilkan tabel keluaran siap pakai."
  - "Apa: Fungsi ini memvalidasi kelengkapan kolom fitur bila feature_cols diberikan, menjalankan .predict(), menambahkan probabilitas prediksi jika estimator mendukung .predict_proba(), lalu mengembalikan DataFrame hasil."
  - "Kenapa: Menyatukan prediksi, probabilitas, dan kolom ID/konteks ke dalam satu DataFrame rapi mempermudah ekspor hasil maupun pengecekan kewajaran prediksi."
  - "Bagaimana: Masukkan model/pipeline terlatih, DataFrame data baru (df_new), daftar nama kolom fitur (feature_cols), dan opsional id_cols untuk menyertakan kolom identitas/referensi."
notes: Jika model memiliki predict_proba(), kolom probabilitas kelas positif (untuk klasifikasi biner) atau probabilitas per kelas (untuk multikelas) akan ditambahkan secara otomatis.
---

```python
import numpy as np  # Mengimpor numpy untuk memeriksa dimensi array probabilitas prediksi
import pandas as pd  # Mengimpor pandas untuk menyusun tabel hasil inferensi batch


def run_batch_inference(  # Mendefinisikan fungsi inferensi batch pada data baru dan penyusun tabel hasil
    model,  # Model atau Pipeline terlatih yang memiliki metode .predict()
    df_new: pd.DataFrame,  # DataFrame data baru yang akan diprediksi
    feature_cols: list[str],  # Daftar nama kolom fitur yang akan dimasukkan ke model
    id_cols: list[str] | None = None,  # Daftar kolom identitas/referensi opsional yang ingin ikut ditampilkan di tabel hasil
    prediction_col: str = "prediction",  # Nama kolom hasil prediksi di tabel keluaran (default 'prediction')
) -> pd.DataFrame:  # Mengembalikan DataFrame berisi kolom ID (jika ada), prediksi, dan probabilitas (jika tersedia)
    missing_cols = [c for c in feature_cols if c not in df_new.columns]  # Mencari kolom fitur yang belum ada pada df_new
    if missing_cols:  # Memeriksa apakah ada kolom fitur yang hilang
        raise KeyError(f"Kolom fitur berikut tidak ditemukan pada data baru: {missing_cols}")  # Melempar error agar ketidaksesuaian skema terdeteksi sejak awal
    X_new = df_new[feature_cols]  # Mengambil subset kolom fitur sesuai urutan feature_cols
    preds = model.predict(X_new)  # Menjalankan prediksi batch pada data baru
    result = pd.DataFrame(index=df_new.index)  # Membuat DataFrame hasil dengan indeks selaras terhadap df_new
    if id_cols:  # Jika pengguna meminta menyertakan kolom identitas/kunci
        for col in id_cols:  # Melakukan iterasi pada setiap nama kolom ID
            if col not in df_new.columns:  # Memastikan kolom ID tersedia pada df_new
                raise KeyError(f"Kolom ID '{col}' tidak ditemukan pada data baru.")  # Melempar error jika kolom ID tidak ada
            result[col] = df_new[col].values  # Menyalin nilai kolom ID ke tabel hasil
    result[prediction_col] = preds  # Menambahkan kolom hasil prediksi utama ke tabel hasil
    if hasattr(model, "predict_proba"):  # Mengecek apakah model/pipeline mendukung keluaran probabilitas kelas
        probs = np.asarray(model.predict_proba(X_new))  # Menghitung matriks probabilitas prediksi untuk tiap baris
        if probs.ndim == 2 and probs.shape[1] == 2:  # Jika klasifikasi biner (2 kolom probabilitas: kelas 0 dan kelas 1)
            result["prob_positive"] = probs[:, 1]  # Menambahkan kolom probabilitas kelas positif (indeks 1)
        elif probs.ndim == 2 and probs.shape[1] > 2:  # Jika klasifikasi multikelas (> 2 kelas)
            classes = getattr(model, "classes_", list(range(probs.shape[1])))  # Mengambil label kelas jika tersedia pada model
            for idx, cls_label in enumerate(classes):  # Melakukan iterasi pada setiap kolom probabilitas kelas
                result[f"prob_{cls_label}"] = probs[:, idx]  # Menambahkan kolom probabilitas per kelas
    return result.reset_index(drop=True)  # Mereset indeks agar rapi dan mengembalikan DataFrame hasil inferensi
```
