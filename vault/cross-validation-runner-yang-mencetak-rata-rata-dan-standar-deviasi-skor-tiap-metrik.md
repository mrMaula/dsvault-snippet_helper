---
id: cross-validation-runner-yang-mencetak-rata-rata-dan-standar-deviasi-skor-tiap-metrik
title: Cross-Validation Runner Printing Mean & Std per Metric
subtitle: Menjalankan cross-validation untuk satu atau beberapa metrik lalu mencetak dan mengembalikan rata-rata serta standar deviasi tiap metrik.
type: helper
category: modeling-baseline
stack: [python, scikit-learn, numpy]
tags: [cross-validation, evaluation, metrics, mean, std, modeling]
assumptions:
  - "Use-case: Dipakai saat membandingkan performa model atau pipeline secara lebih stabil di seluruh fold cross-validation daripada bergantung pada satu kali split."
  - "Apa: Fungsi ini menjalankan cross_validate() pada estimator/pipeline yang diberikan, mencetak rata-rata (mean) dan standar deviasi (std) tiap metrik, lalu mengembalikan ringkasannya dalam bentuk dictionary."
  - "Kenapa: Melihat rata-rata skor saja tidak memperlihatkan seberapa fluktuatif performa model antar-fold; standar deviasi membantu menilai stabilitas model."
  - "Bagaimana: Berikan estimator atau Pipeline yang belum di-fit, fitur X, target y, daftar nama metrik scoring (misalnya ['accuracy', 'f1_macro']), dan objek cv splitter atau jumlah fold (int)."
notes: Menggunakan n_jobs=1 secara default agar aman di lingkungan terbatas seperti WSL2/container atau saat menjalankan banyak eksperimen paralel.
---

```python
import numpy as np  # Mengimpor numpy untuk menghitung rata-rata dan standar deviasi skor antar-fold
from sklearn.base import BaseEstimator  # Mengimpor tipe dasar estimator scikit-learn
from sklearn.model_selection import cross_validate  # Mengimpor cross_validate untuk menghitung banyak metrik sekaligus per fold


def run_cv_metrics(  # Mendefinisikan fungsi runner cross-validation multi-metrik dengan ringkasan mean dan std
    estimator: BaseEstimator,  # Model atau Pipeline scikit-learn yang akan dievaluasi
    X,  # Data fitur input
    y,  # Target/label yang selaras dengan X
    scoring: list[str] | tuple[str, ...],  # Daftar nama metrik scoring scikit-learn (misalnya ['f1', 'roc_auc'])
    cv=5,  # Objek CV splitter atau jumlah fold integer (default 5)
    n_jobs: int = 1,  # Jumlah proses paralel saat menjalankan fold (default 1 agar hemat memori/aman)
) -> dict[str, dict[str, float]]:  # Mengembalikan dictionary {metrik: {'mean': ..., 'std': ...}}
    cv_results = cross_validate(  # Menjalankan proses fit dan evaluasi di tiap fold untuk seluruh metrik
        estimator,  # Estimator/pipeline yang diuji
        X,  # Matriks/DataFrame fitur
        y,  # Vektor/Series target
        scoring=list(scoring),  # Mengonversi scoring ke list agar diterima cross_validate
        cv=cv,  # Menetapkan skema cross-validation
        n_jobs=n_jobs,  # Mengatur tingkat paralelisme proses
        return_train_score=False,  # Fokus pada skor validasi test per fold agar lebih ringkas dan cepat
    )  # Menutup pemanggilan cross_validate
    summary: dict[str, dict[str, float]] = {}  # Menyiapkan dictionary hasil ringkasan mean dan std tiap metrik
    for metric in scoring:  # Melakukan iterasi pada setiap nama metrik yang diminta
        scores = cv_results[f"test_{metric}"]  # Mengambil array skor validasi dari seluruh fold untuk metrik ini
        mean_val = float(np.mean(scores))  # Menghitung rata-rata skor lintas fold
        std_val = float(np.std(scores, ddof=1)) if len(scores) > 1 else 0.0  # Menghitung standar deviasi sampel antar-fold
        summary[metric] = {"mean": round(mean_val, 4), "std": round(std_val, 4)}  # Menyimpan nilai mean dan std yang dibulatkan ke 4 desimal
        print(f"{metric}: mean={summary[metric]['mean']:.4f} (+/- {summary[metric]['std']:.4f})")  # Mencetak ringkasan metrik ke konsol
    return summary  # Mengembalikan dictionary ringkasan seluruh metrik
```
