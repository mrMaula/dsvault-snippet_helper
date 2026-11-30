---
id: ringkasan-metrik-regresi-mae-rmse-mape-r2
title: Regression Metrics Summary (MAE, RMSE, MAPE, R²)
subtitle: Menghitung dan menampilkan empat metrik utama regresi (MAE, RMSE, MAPE, dan R²) untuk menilai akurasi prediksi angka kontinu.
type: snippet
category: model-evaluation-diagnostics
stack: [python, numpy, scikit-learn]
tags: [evaluation, regression, mae, rmse, mape, r2, metrics]
assumptions:
  - "Use-case: Dipakai setelah model regresi menghasilkan prediksi nilai kontinu (seperti harga, permintaan, atau durasi) untuk mengukur besar kesalahan prediksi."
  - "Apa: Snippet ini menghitung MAE, RMSE, MAPE (mengabaikan target bernilai nol agar bebas pembagian nol), dan koefisien determinasi R², lalu mencetaknya dalam bentuk dictionary."
  - "Kenapa: RMSE memberi penalti lebih besar pada kesalahan besar dibanding MAE, MAPE memudahkan pembacaan error dalam persentase, dan R² menunjukkan proporsi variasi target yang dapat dijelaskan model."
  - "Bagaimana: Pastikan variabel y_true dan y_pred sudah tersedia dengan panjang sama dan tidak mengandung NaN sebelum menjalankan snippet ini."
notes: Berhati-hatilah menafsirkan MAPE jika nilai y_true banyak yang mendekati nol karena persentase error bisa melonjak ekstrem.
---

```python
import numpy as np  # Mengimpor numpy untuk operasi akar kuadrat (RMSE) dan masking nilai nol
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score  # Mengimpor fungsi metrik regresi dari scikit-learn

y_true_arr = np.asarray(y_true, dtype=float)  # Mengonversi nilai target asli menjadi array float
y_pred_arr = np.asarray(y_pred, dtype=float)  # Mengonversi nilai prediksi model menjadi array float
non_zero_mask = y_true_arr != 0  # Membuat mask boolean untuk mengecualikan target bernilai nol saat menghitung MAPE
mape = (  # Menghitung Mean Absolute Percentage Error pada baris dengan target non-nol
    float(np.mean(np.abs((y_true_arr[non_zero_mask] - y_pred_arr[non_zero_mask]) / y_true_arr[non_zero_mask])) * 100.0)  # Mengambil rata-rata persentase error absolut
    if np.any(non_zero_mask)  # Memastikan ada minimal satu nilai target bukan nol
    else float("nan")  # Mengembalikan NaN jika seluruh target asli bernilai nol
)  # Menutup perhitungan MAPE
reg_metrics = {  # Menyusun dictionary ringkasan metrik regresi
    "mae": round(float(mean_absolute_error(y_true_arr, y_pred_arr)), 4),  # Menghitung rata-rata kesalahan absolut (Mean Absolute Error)
    "rmse": round(float(np.sqrt(mean_squared_error(y_true_arr, y_pred_arr))), 4),  # Menghitung akar dari rata-rata kuadrat error (Root Mean Squared Error)
    "mape_pct": round(mape, 4) if not np.isnan(mape) else None,  # Menyimpan persentase MAPE yang dibulatkan 4 desimal (atau None jika NaN)
    "r2": round(float(r2_score(y_true_arr, y_pred_arr)), 4),  # Menghitung skor R-squared (koefisien determinasi)
}  # Menutup dictionary metrik regresi
print(reg_metrics)  # Menampilkan ringkasan metrik regresi ke output
```
