---
id: parsing-format-tanggal-campuran-dan-format-mata-uang-angka-indonesia-rp-jt-rb-koma-titik
title: Parse Mixed Dates & Indonesian Currency/Numbers (Rp, jt, rb, Commas/Dots)
subtitle: Mengubah format tanggal campuran dan teks nominal Indonesia (seperti Rp 1,5 jt atau 250.000) menjadi tipe data siap hitung.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [parsing, datetime, currency, rupiah, numbers, cleaning]
assumptions:
  - "Use-case: Dipakai saat data transaksi atau laporan keuangan Indonesia memuat tanggal dengan format berbeda-beda atau nominal uang yang ditulis dengan 'Rp', 'rb', 'jt', atau pemisah ribuan titik/koma."
  - "Apa: Menyediakan dua fungsi helper: parse_mixed_dates untuk mengonversi kolom tanggal ke datetime64, dan parse_id_number untuk mengubah string nominal/angka Indonesia menjadi float."
  - "Kenapa: String seperti 'Rp 1,25 jt' atau '15/08/2026' vs '2026-08-15' tidak bisa langsung dijumlahkan atau diurutkan secara kronologis tanpa dinormalisasi terlebih dahulu."
  - "Bagaimana: Panggil parse_mixed_dates(df, col) untuk kolom tanggal, atau parse_id_number(df, col) untuk kolom angka/rupiah. Nilai yang tidak bisa dikenali menjadi NaT atau NaN tanpa menghentikan seluruh proses."
notes: Untuk angka tanpa satuan 'rb'/'jt'/'m', titik (.) diperlakukan sebagai pemisah ribuan dan koma (,) sebagai pemisah desimal.
---

```python
import re  # Mengimpor regex untuk memisahkan angka dan satuan/pemisah desimal
import pandas as pd  # Mengimpor pandas untuk konversi tanggal dan angka pada DataFrame


def parse_mixed_dates(df: pd.DataFrame, col: str) -> pd.DataFrame:  # Mendefinisikan fungsi parser kolom tanggal dengan format campuran
    out = df.copy()  # Menyalin DataFrame agar data sumber tidak ikut termodifikasi
    parsed = pd.to_datetime(out[col], format="mixed", errors="coerce")  # Mem-parsing beragam format tanggal dan mengubah yang gagal menjadi NaT
    out[col] = parsed  # Menetapkan hasil konversi datetime ke kolom tujuan
    return out  # Mengembalikan DataFrame dengan kolom tanggal bertipe datetime


def _convert_single_id_number(raw: object) -> float:  # Fungsi internal pembantu untuk mengonversi satu nilai nominal/angka Indonesia
    if pd.isna(raw):  # Mengecek apakah nilai input kosong
        return float("nan")  # Mengembalikan NaN jika input memang kosong
    if isinstance(raw, (int, float)):  # Jika sudah bertipe angka (int atau float)
        return float(raw)  # Mengembalikannya langsung sebagai float
    s = str(raw).strip().lower()  # Mengubah nilai menjadi string huruf kecil tanpa spasi tepi
    if not s or s in {"-", "na", "n/a", "null", "none"}:  # Menangani string kosong atau penanda nilai tidak tersedia
        return float("nan")  # Mengembalikan NaN untuk nilai kosong/tidak valid
    multiplier = 1.0  # Mengatur pengali awal bernilai 1.0
    if re.search(r"\b(jt|juta)\b", s):  # Mengecek apakah terdapat satuan juta ('jt' atau 'juta')
        multiplier = 1_000_000.0  # Mengatur pengali menjadi 1 juta
    elif re.search(r"\b(rb|ribu|k)\b", s):  # Mengecek apakah terdapat satuan ribuan ('rb', 'ribu', atau 'k')
        multiplier = 1_000.0  # Mengatur pengali menjadi 1 ribu
    elif re.search(r"\b(m|miliar|milyar)\b", s):  # Mengecek apakah terdapat satuan miliar
        multiplier = 1_000_000_000.0  # Mengatur pengali menjadi 1 miliar
    cleaned = re.sub(r"rp|idr|\b(jt|juta|rb|ribu|k|m|miliar|milyar)\b|\s+", "", s)  # Menghapus label mata uang, satuan, dan spasi
    if "." in cleaned and "," in cleaned:  # Jika ada titik dan koma sekaligus (contoh: 1.250,50)
        cleaned = cleaned.replace(".", "").replace(",", ".")  # Menghapus pemisah ribuan '.' lalu mengubah koma desimal menjadi '.'
    elif "," in cleaned:  # Jika hanya ada koma (contoh: 1250,50 atau 1,5)
        parts = cleaned.split(",")  # Memecah bagian sebelum dan sesudah koma
        if len(parts) == 2 and len(parts[1]) <= 2:  # Menganggap koma sebagai desimal jika digit setelah koma <= 2
            cleaned = f"{parts[0]}.{parts[1]}"  # Mengubah koma menjadi titik desimal
        else:  # Jika digit setelah koma > 2 atau koma berulang
            cleaned = cleaned.replace(",", "")  # Menganggap koma sebagai pemisah ribuan dan menghapusnya
    elif "." in cleaned:  # Jika hanya ada titik (contoh: 150.000 atau 12.5)
        parts = cleaned.split(".")  # Memecah bagian berdasarkan titik
        if len(parts) > 2 or (len(parts) == 2 and len(parts[1]) == 3):  # Mendeteksi pola ribuan ber-titik (mis. 150.000)
            cleaned = cleaned.replace(".", "")  # Menghapus titik pemisah ribuan agar terbaca sebagai angka utuh
    try:  # Mencoba mengubah string angka bersih menjadi float
        return float(cleaned) * multiplier  # Mengalikan angka dengan pengali satuan lalu mengembalikannya
    except ValueError:  # Jika format string tetap tidak bisa dikonversi menjadi float
        return float("nan")  # Mengembalikan NaN secara aman tanpa menghentikan proses


def parse_id_number(df: pd.DataFrame, col: str) -> pd.DataFrame:  # Mendefinisikan fungsi konversi kolom nominal/angka Indonesia ke float
    out = df.copy()  # Menyalin DataFrame agar data asli tidak berubah
    out[col] = out[col].map(_convert_single_id_number)  # Menerapkan fungsi konversi ke setiap baris pada kolom target
    return out  # Mengembalikan DataFrame dengan kolom angka bertipe float
```
