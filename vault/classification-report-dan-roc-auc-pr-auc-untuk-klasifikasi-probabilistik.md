---
id: classification-report-dan-roc-auc-pr-auc-untuk-klasifikasi-probabilistik
title: Classification Report & ROC-AUC / PR-AUC for Probabilistic Classifiers
subtitle: Menampilkan laporan metrik per kelas (classification report) serta menghitung skor ROC-AUC dan PR-AUC dari probabilitas prediksi model.
type: helper
category: model-evaluation-diagnostics
stack: [python, scikit-learn]
tags: [evaluation, classification-report, roc-auc, pr-auc, probability, metrics]
assumptions:
  - "Use-case: Dipakai saat mengevaluasi model klasifikasi yang menghasilkan probabilitas kelas (lewat predict_proba atau decision_function), terutama ketika ingin melihat performa per kelas atau pada data tidak seimbang."
  - "Apa: Fungsi ini mencetak classification_report dalam bentuk dictionary/teks serta menghitung ROC-AUC dan Average Precision (PR-AUC) untuk klasifikasi biner maupun multikelas."
  - "Kenapa: Metrik berbasis threshold tetap (seperti akurasi) bergantung pada batas keputusan 0.5; ROC-AUC dan PR-AUC menilai kualitas pemeringkatan probabilitas di berbagai threshold sekaligus, dan PR-AUC lebih informatif saat kelas positif langka."
  - "Bagaimana: Berikan y_true dan y_pred (label hasil prediksi), serta y_prob opsional (probabilitas kelas positif untuk biner atau matriks probabilitas [n_samples, n_classes] untuk multikelas)."
notes: Untuk klasifikasi biner, y_prob dapat berupa array 1D probabilitas kelas positif atau array 2D hasil predict_proba()[:, 1].
---

```python
import numpy as np  # Mengimpor numpy untuk memproses array probabilitas prediksi
from sklearn.metrics import average_precision_score, classification_report, roc_auc_score  # Mengimpor metrik evaluasi klasifikasi dari scikit-learn


def evaluate_probabilistic_classifier(  # Mendefinisikan fungsi laporan klasifikasi beserta ROC-AUC dan PR-AUC
    y_true,  # Label kelas asli (ground truth)
    y_pred,  # Label kelas hasil prediksi diskret model
    y_prob=None,  # Probabilitas prediksi model (opsional) untuk menghitung ROC-AUC dan PR-AUC
) -> dict:  # Mengembalikan dictionary berisi report, roc_auc, dan pr_auc
    report_text = classification_report(y_true, y_pred, zero_division=0)  # Membuat laporan precision, recall, f1-score, dan support per kelas
    print(report_text)  # Mencetak laporan klasifikasi ke layar
    result: dict = {"classification_report": report_text}  # Menyiapkan dictionary hasil evaluasi
    if y_prob is not None:  # Menghitung ROC-AUC dan PR-AUC hanya jika probabilitas prediksi diberikan
        probs = np.asarray(y_prob)  # Mengonversi input probabilitas ke numpy array
        unique_classes = np.unique(y_true)  # Mengambil daftar label kelas unik pada y_true
        if len(unique_classes) == 2:  # Menangani kasus klasifikasi biner (2 kelas)
            pos_prob = probs[:, 1] if probs.ndim == 2 else probs  # Mengambil kolom probabilitas kelas positif jika array 2D, atau langsung pakai jika 1D
            result["roc_auc"] = round(float(roc_auc_score(y_true, pos_prob)), 4)  # Menghitung luas area di bawah kurva ROC
            result["pr_auc"] = round(float(average_precision_score(y_true, pos_prob)), 4)  # Menghitung luas area di bawah kurva Precision-Recall (PR-AUC)
        else:  # Menangani kasus klasifikasi multikelas (> 2 kelas)
            result["roc_auc"] = round(float(roc_auc_score(y_true, probs, multi_class="ovr", average="macro")), 4)  # Menghitung ROC-AUC multikelas One-vs-Rest rata-rata macro
            result["pr_auc"] = round(float(average_precision_score(y_true, probs, average="macro")), 4)  # Menghitung PR-AUC rata-rata macro lintas kelas
        print(f"ROC-AUC: {result['roc_auc']} | PR-AUC: {result['pr_auc']}")  # Mencetak skor ROC-AUC dan PR-AUC
    return result  # Mengembalikan dictionary hasil evaluasi lengkap
```
