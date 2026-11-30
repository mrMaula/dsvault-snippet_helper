---
id: train-test-split-standar-untuk-regresi-atau-stratified-train-test-split-untuk-klasifikasi
title: Standard Train/Test Split or Stratified Train/Test Split
subtitle: Membagi dataset menjadi data latih dan data uji—otomatis memakai stratifikasi untuk klasifikasi dan pembagian standar untuk regresi.
type: helper
category: data-splitting-validation
stack: [python, pandas, scikit-learn]
tags: [split, train-test, stratify, classification, regression, leakage-free]
assumptions:
  - "Use-case: Dipakai di awal eksperimen machine learning untuk memisahkan data latih (train) dan data uji (test) secara konsisten sebelum preprocessing atau pelatihan model."
  - "Apa: Fungsi ini membagi DataFrame menjadi train_df dan test_df; jika stratify=True dan target bertipe diskret/kategorikal, proporsi kelas dijaga seimbang, sedangkan untuk regresi pembagian dilakukan tanpa stratifikasi."
  - "Kenapa: Mengevaluasi model pada data yang ikut dipakai melatih memicu overfitting dan bias; melakukan split sejak awal mencegah kebocoran informasi dari data uji ke proses pelatihan."
  - "Bagaimana: Masukkan DataFrame, nama kolom target (target_col), test_size (misalnya 0.2 untuk 20% data uji), random_state agar hasil dapat direplikasi, dan atur stratify=False jika target berupa angka kontinu (regresi)."
notes: Pastikan setiap kelas pada target klasifikasi memiliki minimal 2 sampel jika menggunakan stratify=True.
---

```python
import pandas as pd  # Mengimpor pandas untuk mengelola data berbentuk DataFrame
from sklearn.model_selection import train_test_split  # Mengimpor fungsi train_test_split dari scikit-learn


def split_train_test(  # Mendefinisikan fungsi pembagi dataset menjadi data train dan test
    df: pd.DataFrame,  # DataFrame input yang akan dibagi
    target_col: str,  # Nama kolom target/label
    test_size: float = 0.2,  # Proporsi data uji terhadap keseluruhan dataset (default 0.2)
    stratify: bool = True,  # Gunakan stratifikasi kelas jika True (cocok untuk klasifikasi); False untuk regresi
    random_state: int = 42,  # Seed acak agar pembagian konsisten saat dijalankan ulang
) -> tuple[pd.DataFrame, pd.DataFrame]:  # Mengembalikan tuple berisi (train_df, test_df)
    strat_target = df[target_col] if stratify else None  # Mengambil kolom target sebagai acuan stratifikasi jika diaktifkan
    train_df, test_df = train_test_split(  # Membagi DataFrame menjadi dua bagian secara acak atau terstratifikasi
        df,  # Dataset sumber yang dibagi
        test_size=test_size,  # Menetapkan ukuran porsi data uji
        stratify=strat_target,  # Menjaga proporsi label antar-split bila strat_target tidak None
        random_state=random_state,  # Mengunci keacakan agar reproducible
    )  # Menutup pemanggilan train_test_split
    return train_df.copy(), test_df.copy()  # Mengembalikan salinan DataFrame train dan test agar aman dari SettingWithCopyWarning
```
