---
id: pembersihan-teks-dasar-hapus-spasi-berlebih-lowercasing-bersihkan-karakter-aneh
title: Basic Text Cleaning (Whitespace, Lowercase, Special Characters)
subtitle: Membersihkan teks dengan merapikan spasi berlebih, mengubah ke huruf kecil, dan menyaring karakter non-standar.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [text, nlp, cleaning, regex, string]
assumptions:
  - "Use-case: Dipakai pada tahap awal pemrosesan kolom teks bebas (seperti ulasan, judul produk, atau catatan masukan pengguna) sebelum tokenisasi atau pencocokan kata."
  - "Apa: Fungsi ini merapikan spasi ganda/tab/newline menjadi satu spasi, mengubah teks ke lowercase (opsional), dan menghapus karakter khusus yang tidak diperlukan."
  - "Kenapa: Perbedaan spasi, huruf kapital, atau simbol acak membuat teks yang maknanya sama terbaca sebagai string berbeda."
  - "Bagaimana: Berikan DataFrame dan nama kolom teks (col). Atur lowercase=False jika huruf kapital masih ingin dipertahankan, atau keep_punctuation=True jika tanda baca dasar tetap dibutuhkan."
notes: Nilai kosong (NaN/None) tetap dipertahankan sebagai NaN agar tidak berubah menjadi string 'nan'.
---

```python
import re  # Mengimpor modul regex untuk pola pembersihan string
import pandas as pd  # Mengimpor pandas untuk mengolah kolom teks pada DataFrame


def clean_basic_text(  # Mendefinisikan fungsi pembersih teks dasar per kolom DataFrame
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom teks
    col: str,  # Nama kolom teks yang akan dibersihkan
    lowercase: bool = True,  # Mengubah seluruh karakter menjadi huruf kecil jika True
    keep_punctuation: bool = False,  # Mempertahankan tanda baca dasar (.,!?) jika True
) -> pd.DataFrame:  # Mengembalikan DataFrame dengan kolom teks yang sudah dirapikan
    out = df.copy()  # Menyalin DataFrame agar DataFrame asli tidak termodifikasi
    pattern = r"[^0-9a-zA-Z\s.,!?]" if keep_punctuation else r"[^0-9a-zA-Z\s]"  # Menentukan karakter yang dianggap kotor/tidak diinginkan
    cleaned_series = []  # Menyiapkan list untuk menampung hasil pembersihan tiap nilai
    for val in out[col]:  # Melakukan iterasi pada setiap elemen di kolom teks
        if pd.isna(val):  # Memeriksa apakah nilai saat ini kosong (NaN/None)
            cleaned_series.append(pd.NA)  # Mempertahankan nilai kosong sebagai pd.NA
            continue  # Melanjutkan ke elemen berikutnya
        text = str(val)  # Mengonversi nilai menjadi string standar
        if lowercase:  # Mengecek apakah opsi huruf kecil diaktifkan
            text = text.lower()  # Mengubah seluruh huruf menjadi huruf kecil
        text = re.sub(pattern, " ", text)  # Mengganti karakter yang tidak diizinkan dengan spasi
        text = re.sub(r"\s+", " ", text).strip()  # Menyatukan spasi/tab/baris baru berlebih menjadi satu spasi lalu memangkas tepi
        cleaned_series.append(text)  # Menyimpan hasil teks bersih ke list
    out[col] = pd.Series(cleaned_series, index=out.index, dtype="string")  # Menetapkan kembali hasil pembersihan ke kolom dengan tipe string
    return out  # Mengembalikan DataFrame hasil pembersihan teks
```
