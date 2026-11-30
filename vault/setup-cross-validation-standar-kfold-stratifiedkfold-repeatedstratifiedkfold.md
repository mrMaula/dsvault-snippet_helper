---
id: setup-cross-validation-standar-kfold-stratifiedkfold-repeatedstratifiedkfold
title: Standard Cross-Validation Setup (KFold, StratifiedKFold, RepeatedStratifiedKFold)
subtitle: Menyiapkan objek cross-validation standar (KFold, StratifiedKFold, atau RepeatedStratifiedKFold) agar evaluasi model lebih stabil dan konsisten.
type: helper
category: data-splitting-validation
stack: [python, scikit-learn]
tags:
  [
    cross-validation,
    kfold,
    stratified-kfold,
    repeated-stratified-kfold,
    validation,
  ]
assumptions:
  - "Use-case: Dipakai saat mengevaluasi atau membandingkan beberapa model/hyperparameter pada data latih sebelum menguji model terpilih pada test set."
  - "Apa: Fungsi ini membuat dan mengembalikan objek splitter cross-validation dari scikit-learn sesuai mode yang dipilih: 'kfold', 'stratified', atau 'repeated_stratified'."
  - "Kenapa: Satu kali split acak bisa kebetulan menghasilkan skor terlalu tinggi atau terlalu rendah; cross-validation menguji model di beberapa lipatan (folds) agar estimasi performa lebih dapat diandalkan."
  - "Bagaimana: Pilih strategy ('kfold' untuk regresi/umum, 'stratified' untuk klasifikasi menjaga proporsi kelas, atau 'repeated_stratified' untuk klasifikasi dengan pengulangan lipatan), atur n_splits (default 5), n_repeats (untuk repeated), shuffle, dan random_state."
notes: Saat memanggil .split(X, y), pastikan y diteruskan untuk 'stratified' dan 'repeated_stratified' agar stratifikasi kelas berjalan.
---

```python
from sklearn.model_selection import KFold, RepeatedStratifiedKFold, StratifiedKFold  # Mengimpor kelas cross-validation standar dari scikit-learn


def get_cv_splitter(  # Mendefinisikan fungsi pembuat objek cross-validation splitter
    strategy: str = "stratified",  # Jenis strategi CV: 'kfold', 'stratified', atau 'repeated_stratified'
    n_splits: int = 5,  # Jumlah lipatan (folds) pada setiap putaran cross-validation (default 5)
    n_repeats: int = 3,  # Jumlah pengulangan seluruh lipatan; hanya dipakai pada 'repeated_stratified'
    shuffle: bool = True,  # Mengacak urutan data sebelum membagi lipatan jika True
    random_state: int = 42,  # Seed acak agar pembagian lipatan konsisten jika shuffle=True
):  # Mengembalikan instance splitter cross-validation siap pakai untuk .split() atau cross_val_score()
    mode = strategy.lower().strip()  # Menormalkan nama strategi menjadi huruf kecil tanpa spasi tepi
    if mode == "kfold":  # Jika memilih K-Fold standar (umum dipakai pada regresi atau data tanpa target kelas)
        return KFold(  # Membuat objek KFold
            n_splits=n_splits,  # Menetapkan jumlah fold
            shuffle=shuffle,  # Mengatur apakah data diacak terlebih dahulu
            random_state=random_state if shuffle else None,  # Mengunci seed hanya saat shuffle aktif (sesuai aturan scikit-learn)
        )  # Menutup inisialisasi KFold
    if mode == "stratified":  # Jika memilih Stratified K-Fold (menjaga proporsi kelas target di tiap fold)
        return StratifiedKFold(  # Membuat objek StratifiedKFold
            n_splits=n_splits,  # Menetapkan jumlah fold
            shuffle=shuffle,  # Mengatur pengacakan sebelum pembagian fold
            random_state=random_state if shuffle else None,  # Mengunci seed bila shuffle aktif
        )  # Menutup inisialisasi StratifiedKFold
    if mode == "repeated_stratified":  # Jika memilih Repeated Stratified K-Fold (stratified fold diulang beberapa kali)
        return RepeatedStratifiedKFold(  # Membuat objek RepeatedStratifiedKFold
            n_splits=n_splits,  # Menetapkan jumlah fold per pengulangan
            n_repeats=n_repeats,  # Menetapkan berapa kali proses K-Fold diulang
            random_state=random_state,  # Mengunci seed agar seluruh pengulangan dapat direplikasi
        )  # Menutup inisialisasi RepeatedStratifiedKFold
    raise ValueError(f"Strategi cross-validation tidak dikenal: '{strategy}'")  # Melempar error jika nama strategi tidak sesuai pilihan yang didukung
```
