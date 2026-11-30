---
id: baseline-model-dummy-dummyclassifier-dummyregressor-sebagai-patokan-minimum
title: Dummy Baseline Models (DummyClassifier / DummyRegressor) as Minimum Benchmark
subtitle: Membuat model dummy sederhana (tebakan mayoritas/stratified atau rata-rata/median) sebagai batas skor minimum yang wajib dilewati model sungguhan.
type: helper
category: modeling-baseline
stack: [python, scikit-learn]
tags: [modeling, baseline, dummy, benchmark, sanity-check]
assumptions:
  - "Use-case: Dipakai di awal pemodelan untuk menguji apakah model sungguhan benar-benar belajar pola data atau hanya meniru tebakan naif."
  - "Apa: Fungsi ini membuat DummyClassifier (untuk klasifikasi) atau DummyRegressor (untuk regresi) sesuai strategi yang dipilih."
  - "Kenapa: Jika akurasi atau error model ML tidak lebih baik dari tebakan rata-rata/median atau kelas mayoritas, berarti fitur atau alur pemodelan masih bermasalah."
  - "Bagaimana: Pilih task='classification' atau 'regression', atur strategy (misalnya 'most_frequent'/'stratified' untuk klasifikasi, atau 'mean'/'median' untuk regresi), lalu fit dan predict seperti estimator biasa."
notes: Pada dataset klasifikasi yang sangat timpang, skor akurasi dummy bisa terlihat tinggi meski tidak berguna secara praktis.
---

```python
from sklearn.dummy import DummyClassifier, DummyRegressor  # Mengimpor model baseline dummy untuk klasifikasi dan regresi dari scikit-learn


def get_dummy_baseline(  # Mendefinisikan fungsi pembuat model dummy sebagai patokan minimum
    task: str = "classification",  # Jenis tugas: 'classification' atau 'regression'
    strategy: str | None = None,  # Strategi tebakan dummy; jika None otomatis memakai 'most_frequent' atau 'median'
    random_state: int = 42,  # Seed acak untuk strategi acak seperti 'stratified' atau 'uniform'
):  # Mengembalikan instance DummyClassifier atau DummyRegressor
    mode = task.lower().strip()  # Menormalkan nama task menjadi huruf kecil
    if mode in {"classification", "clf"}:  # Jika tugasnya adalah klasifikasi
        chosen = strategy or "most_frequent"  # Memakai 'most_frequent' secara default jika strategi tidak ditentukan
        return DummyClassifier(strategy=chosen, random_state=random_state)  # Mengembalikan objek DummyClassifier
    if mode in {"regression", "reg"}:  # Jika tugasnya adalah regresi
        chosen = strategy or "median"  # Memakai 'median' secara default karena lebih tahan terhadap outlier dibanding mean
        return DummyRegressor(strategy=chosen)  # Mengembalikan objek DummyRegressor
    raise ValueError(f"Task tidak didukung untuk dummy baseline: '{task}'")  # Melempar error jika task bukan klasifikasi atau regresi
```
