---
id: clean-snake-case-columns
title: Normalize DataFrame Column Names to snake_case
subtitle: Merapikan nama-nama kolom DataFrame menjadi format huruf kecil berpisahkan underscore (snake_case).
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [columns, snake-case, preprocessing, cleaning]
assumptions:
  - "Use-case: Dipakai setelah membaca file data mentah (seperti CSV/Excel dari luar) yang nama kolomnya masih berantakan, berspasi, atau bercampur huruf besar-kecil."
  - "Apa: Fungsi ini menyalin DataFrame dan mengubah seluruh nama kolomnya menjadi format snake_case yang konsisten."
  - "Kenapa: Nama kolom dengan spasi, tanda baca, atau kapitalisasi tidak konsisten menyulitkan akses atribut/kueri dan rawan typo saat menulis kode analisis."
  - "Bagaimana: Input harus berupa pandas DataFrame, dan nama kolom berupa string atau bisa dikonversi ke string. DataFrame asli tidak diubah langsung karena fungsi bekerja pada salinan (copy)."
notes: Menghindari spasi, huruf kapital campuran, dan karakter non-alfanumerik pada nama kolom.
---

```python
import re  # Mengimpor modul regular expression untuk memanipulasi pola teks nama kolom
import pandas as pd  # Mengimpor pandas untuk mengolah DataFrame


def to_snake_case_columns(df: pd.DataFrame) -> pd.DataFrame:  # Mendefinisikan fungsi normalisasi nama kolom menjadi snake_case
    out = df.copy()  # Menyalin DataFrame agar DataFrame asli tidak ikut termodifikasi
    cleaned = []  # Menyiapkan list kosong untuk menampung nama kolom yang sudah dirapikan
    for col in out.columns:  # Melakukan iterasi pada setiap nama kolom di DataFrame
        name = re.sub(r"[^0-9a-zA-Z]+", "_", str(col).strip())  # Menghapus spasi tepi lalu mengganti karakter non-alfanumerik menjadi '_'
        name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)  # Menyisipkan '_' di antara huruf kecil/angka dan huruf kapital (CamelCase)
        name = re.sub(r"_+", "_", name).strip("_").lower()  # Menggabungkan '_' beruntun, menghapus '_' di ujung, lalu mengubah ke huruf kecil
        cleaned.append(name or "col")  # Memasukkan nama hasil proses; jika kosong, pakai fallback "col"
    out.columns = cleaned  # Menetapkan daftar nama kolom bersih ke DataFrame salinan
    return out  # Mengembalikan DataFrame dengan nama kolom snake_case
```
