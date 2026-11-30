---
id: eval-classification-metrics
title: Classification Metrics Summary (Accuracy, Precision, Recall, F1)
subtitle: Menghitung dan menampilkan empat metrik utama klasifikasi (accuracy, precision, recall, F1) secara ringkas.
type: snippet
category: model-evaluation-diagnostics
stack: [python, scikit-learn]
tags: [classification, f1, precision, recall, metrics]
assumptions:
  - "Use-case: Dipakai setelah model klasifikasi menghasilkan prediksi untuk mengevaluasi seberapa bagus performa model pada data validasi atau uji."
  - "Apa: Snippet ini menghitung nilai accuracy, precision, recall, dan F1-score, membulatkannya ke 4 angka desimal, lalu mencetak hasilnya dalam bentuk dictionary."
  - "Kenapa: Melihat accuracy saja sering menipu pada data tidak seimbang; precision, recall, dan F1 memberi gambaran kualitas prediksi positif yang lebih adil."
  - "Bagaimana: Pastikan variabel y_true (label asli) dan y_pred (hasil prediksi) sudah tersedia di memori dengan panjang yang sama dan tanpa nilai NaN. Jika jumlah kelas unik tepat 2, otomatis memakai mode 'binary'; jika lebih dari 2, memakai 'weighted'."
notes: Gunakan average='weighted' atau 'macro' untuk klasifikasi multikelas.
---

```python
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score  # Mengimpor fungsi metrik evaluasi klasifikasi dari scikit-learn

avg = "binary" if len(set(y_true)) == 2 else "weighted"  # Memilih rata-rata 'binary' untuk 2 kelas atau 'weighted' untuk lebih dari 2 kelas
metrics = {  # Membuat dictionary untuk menampung hasil seluruh metrik evaluasi
    "accuracy": round(accuracy_score(y_true, y_pred), 4),  # Menghitung proporsi prediksi yang tepat lalu membulatkannya ke 4 desimal
    "precision": round(precision_score(y_true, y_pred, average=avg, zero_division=0), 4),  # Menghitung precision dan menghindari error pembagian nol dengan zero_division=0
    "recall": round(recall_score(y_true, y_pred, average=avg, zero_division=0), 4),  # Menghitung recall dan memberi nilai 0 jika tidak ada prediksi positif yang valid
    "f1": round(f1_score(y_true, y_pred, average=avg, zero_division=0), 4),  # Menghitung F1-score (keseimbangan precision dan recall) lalu membulatkannya ke 4 desimal
}  # Menutup pembuatan dictionary metrik
print(metrics)  # Menampilkan ringkasan metrik ke layar/output
```
