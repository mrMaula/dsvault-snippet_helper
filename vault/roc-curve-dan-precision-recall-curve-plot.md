---
id: roc-curve-dan-precision-recall-curve-plot
title: ROC Curve & Precision-Recall Curve Plot
subtitle: Menampilkan grafik ROC curve (beserta skor AUC) dan Precision-Recall curve (beserta skor AP) untuk klasifikasi biner.
type: helper
category: data-visualization
stack: [python, matplotlib, scikit-learn]
tags: [visualization, roc-curve, precision-recall-curve, auc, classification]
assumptions:
  - "Use-case: Dipakai saat mengevaluasi model klasifikasi biner berbasis probabilitas untuk melihat trade-off antar-threshold secara visual."
  - "Apa: Fungsi ini menggambar ROC curve dan Precision-Recall curve dalam dua subplot berdampingan lengkap dengan nilai AUC dan Average Precision (PR-AUC) pada legenda."
  - "Kenapa: Kurva ini membantu membandingkan kualitas ranking probabilitas model dan memilih titik operasi yang paling sesuai dengan kebutuhan presisi maupun recall."
  - "Bagaimana: Berikan y_true (label biner 0/1) dan y_score (probabilitas kelas positif atau decision_function)."
notes: Precision-Recall curve sangat berguna ketika kelas positif jauh lebih sedikit dibanding kelas negatif.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk membuat plot dua panel dan menampilkan grafik
import numpy as np  # Mengimpor numpy untuk memastikan array y_true dan y_score berformat standar
from sklearn.metrics import (  # Mengimpor fungsi kurva dan skor luas area klasifikasi biner
    auc,  # Menghitung luas area di bawah kurva ROC
    average_precision_score,  # Menghitung skor Average Precision (PR-AUC)
    precision_recall_curve,  # Menghitung titik precision, recall, dan threshold
    roc_curve,  # Menghitung titik False Positive Rate, True Positive Rate, dan threshold
)  # Menutup daftar impor metrik


def plot_roc_and_pr_curves(y_true, y_score) -> None:  # Mendefinisikan fungsi plot gabungan ROC curve dan Precision-Recall curve
    y_t = np.asarray(y_true)  # Mengonversi label asli menjadi numpy array
    y_s = np.asarray(y_score, dtype=float)  # Mengonversi skor/probabilitas prediksi menjadi array float
    fpr, tpr, _ = roc_curve(y_t, y_s)  # Menghitung False Positive Rate (FPR) dan True Positive Rate (TPR) pada berbagai threshold
    roc_auc = auc(fpr, tpr)  # Menghitung nilai ROC-AUC dari pasangan (fpr, tpr)
    precision, recall, _ = precision_recall_curve(y_t, y_s)  # Menghitung precision dan recall pada berbagai threshold
    pr_auc = average_precision_score(y_t, y_s)  # Menghitung nilai Average Precision (PR-AUC)
    fig, (ax_roc, ax_pr) = plt.subplots(1, 2, figsize=(10.5, 4.2))  # Membuat figur dengan 2 subplot horizontal (kiri ROC, kanan PR)
    ax_roc.plot(fpr, tpr, label=f"ROC (AUC = {roc_auc:.4f})", color="#2563eb", linewidth=2)  # Menggambar kurva ROC dengan skor AUC di legenda
    ax_roc.plot([0, 1], [0, 1], linestyle="--", color="#94a3b8", label="Random Baseline")  # Menggambar garis diagonal acuan tebakan acak
    ax_roc.set_xlabel("False Positive Rate")  # Memberi label sumbu X pada ROC curve
    ax_roc.set_ylabel("True Positive Rate")  # Memberi label sumbu Y pada ROC curve
    ax_roc.set_title("ROC Curve")  # Memberi judul subplot kiri
    ax_roc.legend(loc="lower right")  # Menampilkan legenda di pojok kanan bawah
    ax_pr.plot(recall, precision, label=f"PR (AP = {pr_auc:.4f})", color="#059669", linewidth=2)  # Menggambar kurva Precision-Recall dengan skor AP di legenda
    ax_pr.set_xlabel("Recall")  # Memberi label sumbu X pada PR curve
    ax_pr.set_ylabel("Precision")  # Memberi label sumbu Y pada PR curve
    ax_pr.set_title("Precision-Recall Curve")  # Memberi judul subplot kanan
    ax_pr.legend(loc="lower left")  # Menampilkan legenda di pojok kiri bawah
    plt.tight_layout()  # Merapikan jarak antar-subplot agar tidak saling menimpa
    plt.show()  # Menampilkan plot ke layar
```
