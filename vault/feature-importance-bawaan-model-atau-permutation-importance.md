---
id: feature-importance-bawaan-model-atau-permutation-importance
title: Model Built-In Feature Importance & Permutation Importance
subtitle: Mengambil tingkat kepentingan fitur (feature importance) bawaan model berbasis pohon atau menghitung permutation importance pada data validasi/uji.
type: helper
category: model-evaluation-diagnostics
stack: [python, pandas, scikit-learn]
tags:
  [
    feature-importance,
    permutation-importance,
    interpretability,
    diagnostics,
    features,
  ]
assumptions:
  - "Use-case: Dipakai setelah melatih model untuk mengetahui fitur mana yang paling berpengaruh terhadap prediksi dan mengidentifikasi fitur yang nyaris tidak berkontribusi."
  - "Apa: Menyediakan get_builtin_feature_importance (untuk estimator yang memiliki atribut feature_importances_) dan compute_permutation_importance (mengukur penurunan skor metrik saat nilai satu fitur diacak)."
  - "Kenapa: Feature importance bawaan pohon bisa bias ke fitur ber-kardinalitas tinggi pada data latih; permutation importance pada data validasi/uji memberi gambaran dampak fitur terhadap generalisasi model."
  - "Bagaimana: Untuk built-in importance, berikan model yang sudah di-fit dan daftar feature_names. Untuk permutation importance, berikan estimator yang sudah di-fit, X_eval, y_eval, dan feature_names."
notes: Permutation importance sebaiknya dihitung pada data validasi atau test set agar mencerminkan pengaruh fitur terhadap data yang belum terlihat saat training.
---

```python
import pandas as pd  # Mengimpor pandas untuk menyusun tabel peringkat kepentingan fitur
from sklearn.inspection import permutation_importance  # Mengimpor permutation_importance dari scikit-learn


def get_builtin_feature_importance(model, feature_names: list[str]) -> pd.DataFrame:  # Mendefinisikan fungsi pembaca feature_importances_ bawaan model
    if not hasattr(model, "feature_importances_"):  # Memeriksa apakah model memiliki atribut feature_importances_
        raise AttributeError("Model tidak memiliki atribut 'feature_importances_'; gunakan permutation importance.")  # Memberi pesan error yang jelas
    importances = model.feature_importances_  # Mengambil array nilai kepentingan fitur dari model terlatih
    df_imp = pd.DataFrame({  # Menyusun nama fitur dan nilai kepentingannya ke dalam DataFrame
        "feature": list(feature_names),  # Daftar nama fitur yang selaras dengan urutan array importance
        "importance": importances,  # Nilai kepentingan fitur bawaan model
    })  # Menutup pembuatan DataFrame
    return df_imp.sort_values(by="importance", ascending=False).reset_index(drop=True)  # Mengurutkan fitur dari yang paling berpengaruh ke terendah


def compute_permutation_importance(  # Mendefinisikan fungsi penghitung permutation importance pada data evaluasi
    estimator,  # Model atau Pipeline yang sudah di-fit sebelumnya
    X_eval,  # Data fitur evaluasi (sebaiknya validation atau test set)
    y_eval,  # Target evaluasi yang selaras dengan X_eval
    feature_names: list[str],  # Daftar nama kolom fitur asli sebelum transformasi (atau nama fitur setelah preprocessing)
    scoring: str | None = None,  # Metrik scoring opsional; None berarti memakai skor bawaan estimator (.score)
    n_repeats: int = 10,  # Jumlah pengulangan pengacakan per fitur agar estimasi lebih stabil
    random_state: int = 42,  # Seed acak untuk menjaga pengacakan fitur konsisten
) -> pd.DataFrame:  # Mengembalikan DataFrame berisi rata-rata dan standar deviasi penurunan skor per fitur
    perm = permutation_importance(  # Menjalankan perhitungan permutation importance
        estimator=estimator,  # Model/pipeline terlatih
        X=X_eval,  # Fitur evaluasi
        y=y_eval,  # Target evaluasi
        scoring=scoring,  # Metrik evaluasi penurunan performa
        n_repeats=n_repeats,  # Jumlah repetisi pengacakan nilai tiap fitur
        random_state=random_state,  # Seed acak
    )  # Menutup pemanggilan permutation_importance
    df_perm = pd.DataFrame({  # Menyusun hasil rata-rata dan standar deviasi importance ke DataFrame
        "feature": list(feature_names),  # Nama fitur
        "importance_mean": perm.importances_mean.round(4),  # Rata-rata penurunan skor ketika nilai fitur ini diacak
        "importance_std": perm.importances_std.round(4),  # Standar deviasi penurunan skor lintas repetisi
    })  # Menutup pembuatan DataFrame
    return df_perm.sort_values(by="importance_mean", ascending=False).reset_index(drop=True)  # Mengurutkan dari pengaruh terbesar ke terkecil
```
