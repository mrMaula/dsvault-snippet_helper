---
id: normalisasi-teks-bahasa-indonesia-slang-umum-singkatan-tanda-baca-berulang
title: Indonesian Text Normalization (Slang, Abbreviations, Repeated Punctuation)
subtitle: Menormalkan kata gaul/singkatan bahasa Indonesia umum serta meringkas huruf atau tanda baca yang berulang berlebihan.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [indonesian, nlp, slang, normalization, text-cleaning]
assumptions:
  - "Use-case: Dipakai saat mengolah komentar media sosial, chat, atau ulasan berbahasa Indonesia yang penuh singkatan, bahasa gaul, atau penulisan ekspresif berlebih."
  - "Apa: Fungsi ini mengubah huruf/tanda baca berulang berlebihan (misalnya 'baguuusss' atau '???'), lalu mengganti kata slang/singkatan sesuai kamus normalisasi."
  - "Kenapa: Variasi ejaan seperti 'yg', 'ga/gak/nggak', atau 'bgt' memecah frekuensi kata yang sama sehingga analisis sentimen atau frekuensi kata menjadi kurang akurat."
  - "Bagaimana: Berikan DataFrame dan nama kolom teks; kamus slang bawaan sudah mencakup kata umum dan bisa ditambah/ditimpa lewat parameter extra_slang."
notes: Penggantian kata dilakukan per token kata utuh (\b...\b) agar tidak merusak bagian kata lain yang kebetulan mirip.
---

```python
import re  # Mengimpor regex untuk mencocokkan batas kata dan karakter berulang
import pandas as pd  # Mengimpor pandas untuk memproses kolom teks

DEFAULT_SLANG_MAP: dict[str, str] = {  # Kamus dasar kata slang dan singkatan bahasa Indonesia yang umum
    "yg": "yang",  # Menormalkan 'yg' menjadi 'yang'
    "dgn": "dengan",  # Menormalkan 'dgn' menjadi 'dengan'
    "dg": "dengan",  # Menormalkan 'dg' menjadi 'dengan'
    "ga": "tidak",  # Menormalkan 'ga' menjadi 'tidak'
    "gak": "tidak",  # Menormalkan 'gak' menjadi 'tidak'
    "nggak": "tidak",  # Menormalkan 'nggak' menjadi 'tidak'
    "gk": "tidak",  # Menormalkan 'gk' menjadi 'tidak'
    "bgt": "banget",  # Menormalkan 'bgt' menjadi 'banget'
    "aja": "saja",  # Menormalkan 'aja' menjadi 'saja'
    "udh": "sudah",  # Menormalkan 'udh' menjadi 'sudah'
    "sdh": "sudah",  # Menormalkan 'sdh' menjadi 'sudah'
    "blm": "belum",  # Menormalkan 'blm' menjadi 'belum'
    "tdk": "tidak",  # Menormalkan 'tdk' menjadi 'tidak'
    "krn": "karena",  # Menormalkan 'krn' menjadi 'karena'
}  # Menutup kamus slang bawaan


def normalize_indonesian_text(  # Mendefinisikan fungsi normalisasi teks bahasa Indonesia
    df: pd.DataFrame,  # DataFrame input yang memiliki kolom teks
    col: str,  # Nama kolom teks yang akan dinormalkan
    extra_slang: dict[str, str] | None = None,  # Kamus tambahan atau pengganti mapping kata slang
) -> pd.DataFrame:  # Mengembalikan DataFrame dengan kolom teks ternormalisasi
    out = df.copy()  # Menyalin DataFrame agar data asli tidak berubah
    slang_map = {**DEFAULT_SLANG_MAP, **(extra_slang or {})}  # Menggabungkan kamus default dengan kamus tambahan pengguna
    normalized: list[str | object] = []  # Menyiapkan list hasil normalisasi tiap baris
    for val in out[col]:  # Melakukan iterasi pada setiap nilai dalam kolom teks
        if pd.isna(val):  # Mengecek jika nilai kosong
            normalized.append(pd.NA)  # Menjaga nilai kosong tetap pd.NA
            continue  # Lanjut ke baris berikutnya
        text = str(val).lower().strip()  # Mengubah teks ke huruf kecil dan memotong spasi di ujung
        text = re.sub(r"([a-z])\1{2,}", r"\1\1", text)  # Meringkas huruf berulang >=3 kali (mis. 'baguuus') menjadi maksimal 2 huruf
        text = re.sub(r"([!?.,])\1+", r"\1", text)  # Meringkas tanda baca berulang (mis. '???' atau '!!!') menjadi satu tanda
        for src, dst in slang_map.items():  # Melakukan iterasi pada setiap pasangan kata slang dan kata baku
            text = re.sub(rf"\b{re.escape(src)}\b", dst, text)  # Mengganti hanya kata utuh yang cocok dengan kunci slang
        text = re.sub(r"\s+", " ", text).strip()  # Merapikan spasi ganda sisa proses penggantian
        normalized.append(text)  # Menyimpan teks hasil normalisasi
    out[col] = pd.Series(normalized, index=out.index, dtype="string")  # Menyimpan kolom hasil normalisasi ke DataFrame salinan
    return out  # Mengembalikan DataFrame hasil normalisasi
```
