---
id: threshold-tuning-pada-probabilitas-klasifikasi-untuk-mengoptimalkan-f1-precision-atau-recall
title: Probability Threshold Tuning for F1, Precision, or Recall
subtitle: Mencari ambang batas probabilitas (threshold) terbaik untuk klasifikasi biner guna mengoptimalkan F1-score, precision, atau recall.
type: helper
category: model-evaluation-diagnostics
stack: [python, numpy, scikit-learn]
tags: [threshold-tuning, classification, f1, precision, recall, probability]
assumptions:
  - "Use-case: Dipakai pada klasifikasi biner ketika threshold bawaan 0.5 kurang sesuai dengan kebutuhan bisnis (misalnya saat biaya false negative jauh lebih mahal daripada false positive)."
  - "Apa: Fungsi ini menguji rentang threshold probabilitas dan mengembalikan threshold terbaik beserta skor metrik target ('f1', 'precision', atau 'recall') dan tabel evaluasi tiap threshold."
  - "Kenapa: Menurunkan atau menaikkan threshold probabilitas memungkinkan kita mengatur kompromi antara menangkap lebih banyak kasus positif (recall) dan menekan alarm palsu (precision) tanpa melatih ulang model."
  - "Bagaimana: Masukkan y_true (label biner 0/1), y_prob (probabilitas kelas positif), pilih metric ('f1', 'precision', atau 'recall'), dan atur min_recall atau min_precision bila perlu batas minimum."
notes: Lakukan tuning threshold pada data validasi (bukan test set) agar evaluasi akhir pada test set tetap objektif.
---

```python
import numpy as np  # Mengimpor numpy untuk membuat grid threshold dan menghitung metrik per ambang batas
import pandas as pd  # Mengimpor pandas untuk menyusun tabel hasil tiap threshold
from sklearn.metrics import f1_score, precision_score, recall_score  # Mengimpor fungsi metrik klasifikasi biner dari scikit-learn


def find_best_threshold(  # Mendefinisikan fungsi pencari threshold probabilitas optimal pada klasifikasi biner
    y_true,  # Label biner asli (0 dan 1)
    y_prob,  # Array probabilitas kelas positif (nilai antara 0.0 dan 1.0)
    metric: str = "f1",  # Metrik yang ingin dioptimalkan: 'f1', 'precision', atau 'recall'
    thresholds: np.ndarray | None = None,  # Grid threshold opsional; jika None akan diuji dari 0.05 hingga 0.95
    min_precision: float | None = None,  # Batas minimal precision opsional yang harus dipenuhi threshold
    min_recall: float | None = None,  # Batas minimal recall opsional yang harus dipenuhi threshold
) -> tuple[float, float, pd.DataFrame]:  # Mengembalikan (best_threshold, best_score, tabel_hasil_threshold)
    y_true_arr = np.asarray(y_true)  # Mengonversi label asli menjadi numpy array
    y_prob_arr = np.asarray(y_prob, dtype=float)  # Mengonversi probabilitas prediksi menjadi array float
    grid = thresholds if thresholds is not None else np.linspace(0.05, 0.95, 19)  # Menyiapkan daftar nilai threshold yang akan diuji
    rows: list[dict] = []  # Menyiapkan list untuk menyimpan metrik pada setiap threshold
    for th in grid:  # Melakukan iterasi pada setiap kandidat threshold
        preds = (y_prob_arr >= th).astype(int)  # Mengubah probabilitas menjadi prediksi kelas 0/1 berdasarkan ambang batas th
        p = float(precision_score(y_true_arr, preds, zero_division=0))  # Menghitung precision pada threshold saat ini
        r = float(recall_score(y_true_arr, preds, zero_division=0))  # Menghitung recall pada threshold saat ini
        f1 = float(f1_score(y_true_arr, preds, zero_division=0))  # Menghitung F1-score pada threshold saat ini
        eligible = True  # Menandai threshold lolos syarat batas minimum secara default
        if min_precision is not None and p < min_precision:  # Memeriksa apakah precision berada di bawah batas minimum yang diminta
            eligible = False  # Menandai threshold tidak memenuhi syarat
        if min_recall is not None and r < min_recall:  # Memeriksa apakah recall berada di bawah batas minimum yang diminta
            eligible = False  # Menandai threshold tidak memenuhi syarat
        rows.append({  # Mencatat hasil evaluasi pada threshold ini
            "threshold": round(float(th), 4),  # Nilai ambang batas probabilitas
            "precision": round(p, 4),  # Nilai precision
            "recall": round(r, 4),  # Nilai recall
            "f1": round(f1, 4),  # Nilai F1-score
            "eligible": eligible,  # Status apakah memenuhi syarat minimum
        })  # Menutup dictionary baris hasil
    df_res = pd.DataFrame(rows)  # Menyusun seluruh catatan ke dalam pandas DataFrame
    metric_key = metric.lower().strip()  # Menormalkan nama metrik target menjadi huruf kecil
    if metric_key not in {"f1", "precision", "recall"}:  # Memvalidasi nama metrik target
        raise ValueError(f"Metrik tidak didukung untuk threshold tuning: '{metric}'")  # Melempar error jika metrik tidak dikenali
    candidates = df_res[df_res["eligible"]] if df_res["eligible"].any() else df_res  # Memilih kandidat yang memenuhi syarat jika ada, atau seluruh grid sebagai fallback
    best_row = candidates.sort_values(by=metric_key, ascending=False).iloc[0]  # Mengambil baris dengan skor metrik tertinggi
    return float(best_row["threshold"]), float(best_row[metric_key]), df_res  # Mengembalikan threshold terbaik, skor terbaik, dan tabel lengkap
```
