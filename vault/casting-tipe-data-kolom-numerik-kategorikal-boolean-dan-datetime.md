---
id: casting-tipe-data-kolom-numerik-kategorikal-boolean-dan-datetime
title: Cast DataFrame Columns to Numeric, Categorical, Boolean, or Datetime
subtitle: Mengubah tipe data beberapa kolom sekaligus ke bentuk numerik, kategori, boolean, atau tanggal/waktu dengan aman.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [casting, dtype, numeric, categorical, boolean, datetime, cleaning]
assumptions:
  - "Use-case: Dipakai setelah membaca data mentah agar setiap kolom memiliki tipe data yang tepat sebelum agregasi, filter tanggal, atau pelatihan model."
  - "Apa: Fungsi ini menerima mapping {nama_kolom: target_tipe} ('numeric', 'category', 'bool', atau 'datetime') dan mengonversi tiap kolom sesuai aturan yang aman."
  - "Kenapa: Tipe data yang keliru menyebabkan operasi seperti pengurutan tanggal, penjumlahan angka, atau penghematan memori kategori tidak berjalan semestinya."
  - "Bagaimana: Berikan DataFrame dan dictionary type_map, misalnya {'age': 'numeric', 'gender': 'category', 'is_active': 'bool', 'created_at': 'datetime'}."
notes: Nilai yang tidak bisa dikonversi pada 'numeric' atau 'datetime' akan berubah menjadi NaN/NaT daripada menghentikan seluruh skrip.
---

```python
import pandas as pd  # Mengimpor pandas untuk konversi tipe data kolom DataFrame

_TRUE_TOKENS = {"1", "true", "t", "yes", "y", "ya", "benar"}  # Kumpulan string yang dianggap bernilai True
_FALSE_TOKENS = {"0", "false", "f", "no", "n", "tidak", "bukan", "salah"}  # Kumpulan string yang dianggap bernilai False


def _to_bool_series(s: pd.Series) -> pd.Series:  # Fungsi pembantu untuk mengonversi Series ke tipe boolean secara aman
    def _map_val(v: object) -> object:  # Memetakan satu nilai ke True, False, atau pd.NA
        if pd.isna(v):  # Jika nilai kosong
            return pd.NA  # Mengembalikan pd.NA
        if isinstance(v, bool):  # Jika sudah bertipe boolean
            return v  # Mengembalikannya apa adanya
        if isinstance(v, (int, float)):  # Jika bertipe angka
            if v == 1:  # Angka 1 dianggap True
                return True  # Mengembalikan True
            if v == 0:  # Angka 0 dianggap False
                return False  # Mengembalikan False
            return pd.NA  # Angka selain 0/1 dianggap pd.NA
        token = str(v).strip().lower()  # Menormalkan string menjadi huruf kecil tanpa spasi tepi
        if token in _TRUE_TOKENS:  # Mencocokkan token yang berarti benar/aktif
            return True  # Mengembalikan True
        if token in _FALSE_TOKENS:  # Mencocokkan token yang berarti salah/tidak aktif
            return False  # Mengembalikan False
        return pd.NA  # Mengembalikan pd.NA jika token tidak dikenali
    return s.map(_map_val).astype("boolean")  # Menerapkan pemetaan dan mengonversi menjadi nullable boolean pandas


def cast_columns(df: pd.DataFrame, type_map: dict[str, str]) -> pd.DataFrame:  # Mendefinisikan fungsi konversi tipe data multi-kolom
    out = df.copy()  # Menyalin DataFrame agar data sumber tidak berubah
    for col, target in type_map.items():  # Melakukan iterasi pada setiap pasangan kolom dan target tipe
        if col not in out.columns:  # Mengecek apakah nama kolom ada di dalam DataFrame
            raise KeyError(f"Kolom '{col}' tidak ditemukan pada DataFrame")  # Memberi peringatan jika kolom tidak ada
        kind = target.lower().strip()  # Menyeragamkan nama tipe target ke huruf kecil
        if kind == "numeric":  # Jika target tipe adalah angka
            out[col] = pd.to_numeric(out[col], errors="coerce")  # Mengonversi ke int/float dan mengubah nilai gagal menjadi NaN
        elif kind == "category":  # Jika target tipe adalah kategori
            out[col] = out[col].astype("category")  # Mengubah kolom menjadi tipe category pandas untuk efisiensi memori
        elif kind == "bool" or kind == "boolean":  # Jika target tipe adalah boolean
            out[col] = _to_bool_series(out[col])  # Mengonversi nilai ke boolean dengan helper khusus
        elif kind == "datetime":  # Jika target tipe adalah tanggal/waktu
            out[col] = pd.to_datetime(out[col], errors="coerce")  # Mengonversi ke datetime64 dan mengubah nilai gagal menjadi NaT
        else:  # Jika target tipe tidak didukung
            raise ValueError(f"Tipe target tidak didukung: '{target}'")  # Melempar error jika nama tipe tidak dikenali
    return out  # Mengembalikan DataFrame dengan tipe data yang sudah diperbarui
```
