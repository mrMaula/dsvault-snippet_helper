---
id: shap-summary-force-bar-plot-dasar-untuk-interpretasi-model
title: Basic SHAP Values & Summary / Bar Plot for Model Interpretation
subtitle: Menghitung nilai SHAP dan menampilkan ringkasan pengaruh fitur secara global (bar/beeswarm summary plot) untuk menjelaskan prediksi model.
type: snippet
category: model-evaluation-diagnostics
stack: [python, shap, matplotlib]
tags: [shap, interpretability, explainability, xai, diagnostics, plot]
assumptions:
  - "Use-case: Dipakai saat ingin menjelaskan bagaimana tiap fitur mendorong atau menekan prediksi model secara keseluruhan maupun per baris sampel."
  - "Apa: Snippet ini membuat SHAP Explainer untuk model yang sudah dilatih, menghitung nilai SHAP pada sampel fitur X_sample, lalu menampilkan ringkasan bar plot (rata-rata |SHAP|) dan summary beeswarm plot."
  - "Kenapa: SHAP berbasis teori permainan (Shapley values) memberikan kontribusi fitur yang konsisten dan mudah dipahami dibanding interpretasi ad-hoc."
  - "Bagaimana: Pastikan paket 'shap' dan 'matplotlib' terpasang, serta variabel 'model' (sudah di-fit) dan 'X_sample' (DataFrame/array fitur) sudah tersedia. Gunakan sampel (misalnya 200-1.000 baris) pada dataset besar agar waktu komputasi tetap cepat."
notes: Untuk model berbasis pohon (seperti XGBoost, LightGBM, atau Random Forest), shap.Explainer(model, X_sample) atau shap.TreeExplainer(model) umumnya berjalan sangat cepat.
---

```python
import matplotlib.pyplot as plt  # Mengimpor matplotlib untuk mengatur dan menampilkan figur plot SHAP
import shap  # Mengimpor library shap untuk menghitung nilai kontribusi fitur (Shapley values)

explainer = shap.Explainer(model, X_sample)  # Membuat objek explainer SHAP yang sesuai dengan tipe model dan data sampel
shap_values = explainer(X_sample)  # Menghitung nilai SHAP untuk setiap fitur pada setiap baris di X_sample

shap.plots.bar(shap_values, max_display=15, show=False)  # Menggambar bar plot 15 fitur paling berpengaruh berdasarkan rata-rata |SHAP|
plt.title("SHAP Global Feature Importance (Mean |SHAP|)")  # Memberi judul pada bar plot SHAP
plt.tight_layout()  # Merapikan tata letak elemen plot
plt.show()  # Menampilkan bar plot SHAP

shap.plots.beeswarm(shap_values, max_display=15, show=False)  # Menggambar beeswarm summary plot untuk melihat arah dampak (positif/negatif) dan nilai fitur
plt.title("SHAP Summary Plot")  # Memberi judul pada summary plot SHAP
plt.tight_layout()  # Merapikan tata letak plot agar tidak terpotong
plt.show()  # Menampilkan summary beeswarm plot SHAP
```
