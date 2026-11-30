---
id: samarkan-masking-data-sensitif-sederhana-email-nomor-telepon-nik-id
title: Mask Sensitive Data Simply (Email, Phone Number, NIK / ID)
subtitle: Menyamarkan alamat email, nomor telepon, atau nomor identitas (NIK/ID) agar data lebih aman sebelum dibagikan atau dianalisis.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [masking, privacy, pii, email, phone, cleaning]
assumptions:
  - "Use-case: Dipakai sebelum membagikan dataset sampel, mengirim data ke notebook eksplorasi tim, atau menyimpan snapshot data yang mengandung informasi pribadi (PII)."
  - "Apa: Fungsi ini menyamarkan pola email (mis. a***@domain.com), nomor telepon (menyisakan 4 digit terakhir), atau NIK/ID (menyisakan awal dan akhir) sesuai jenis kolom yang dipilih."
  - "Kenapa: Membantu mengurangi risiko kebocoran data pribadi/identitas sensitif di luar lingkungan produksi atau penyimpanan data mentah."
  - "Bagaimana: Berikan DataFrame dan mapping {nama_kolom: kind}, dengan kind berupa 'email', 'phone', atau 'id'."
notes: Masking sederhana ini cocok untuk kebutuhan anonymization dasar/ringan; untuk kepatuhan regulasi ketat tetap gunakan kebijakan keamanan dan audit data yang sesuai.
---

```python
import re  # Mengimpor regex untuk membersihkan karakter dan memformat masking
import pandas as pd  # Mengimpor pandas untuk memproses kolom pada DataFrame


def _mask_email(val: str) -> str:  # Fungsi pembantu untuk menyamarkan alamat email
    if "@" not in val:  # Jika format bukan email (tidak ada '@')
        return "***"  # Mengembalikan tanda samaran standar
    local, domain = val.split("@", 1)  # Memisahkan bagian nama pengguna (sebelum '@') dan domain (setelah '@')
    prefix = local[0] if local else "*"  # Mengambil karakter pertama nama pengguna atau '*' jika kosong
    return f"{prefix}***@{domain}"  # Menggabungkan samaran bagian depan dengan nama domain


def _mask_phone(val: str) -> str:  # Fungsi pembantu untuk menyamarkan nomor telepon
    digits = re.sub(r"\D", "", val)  # Mengambil hanya digit angka dari nomor telepon
    if len(digits) <= 4:  # Jika jumlah digit sangat pendek (<= 4 digit)
        return "*" * len(digits) if digits else "***"  # Menyamarkan seluruh digit yang ada
    return f"{'*' * (len(digits) - 4)}{digits[-4:]}"  # Menyembunyikan digit awal dengan '*' dan menyisakan 4 digit terakhir


def _mask_id(val: str) -> str:  # Fungsi pembantu untuk menyamarkan NIK atau kode ID
    s = val.strip()  # Menghapus spasi di awal dan akhir nilai ID
    if len(s) <= 4:  # Jika panjang ID terlalu pendek (<= 4 karakter)
        return "*" * len(s) if s else "***"  # Menyamarkan seluruh karakter
    return f"{s[:2]}{'*' * (len(s) - 4)}{s[-2:]}"  # Menyisakan 2 karakter awal dan 2 karakter akhir, lalu menyamarkan bagian tengah


def mask_sensitive_columns(df: pd.DataFrame, column_kinds: dict[str, str]) -> pd.DataFrame:  # Mendefinisikan fungsi penyamaran kolom sensitif
    out = df.copy()  # Menyalin DataFrame agar data sumber tidak ikut berubah
    for col, kind in column_kinds.items():  # Melakukan iterasi pada setiap pasangan nama kolom dan jenis penyamaran
        if col not in out.columns:  # Memastikan kolom ada pada DataFrame
            raise KeyError(f"Kolom '{col}' tidak ditemukan pada DataFrame")  # Melempar error jika nama kolom tidak ada
        mode = kind.lower().strip()  # Menyeragamkan jenis masking menjadi huruf kecil
        masked_vals: list[object] = []  # Menyiapkan list untuk menyimpan nilai yang sudah disamarkan
        for raw in out[col]:  # Melakukan iterasi pada setiap baris di kolom tersebut
            if pd.isna(raw):  # Mengecek jika nilai kosong
                masked_vals.append(pd.NA)  # Menjaga nilai kosong tetap pd.NA
                continue  # Lanjut ke nilai berikutnya
            text = str(raw).strip()  # Mengubah nilai menjadi string
            if mode == "email":  # Jika jenis penyamaran adalah email
                masked_vals.append(_mask_email(text))  # Menerapkan masking email
            elif mode == "phone":  # Jika jenis penyamaran adalah nomor telepon
                masked_vals.append(_mask_phone(text))  # Menerapkan masking nomor telepon
            elif mode == "id":  # Jika jenis penyamaran adalah ID/NIK
                masked_vals.append(_mask_id(text))  # Menerapkan masking ID/NIK
            else:  # Jika jenis masking tidak dikenali
                raise ValueError(f"Jenis masking tidak didukung: '{kind}'")  # Memberi pesan error jika mode tidak valid
        out[col] = pd.Series(masked_vals, index=out.index, dtype="string")  # Memperbarui kolom pada DataFrame hasil
    return out  # Mengembalikan DataFrame yang kolom sensitifnya sudah disamarkan
```
