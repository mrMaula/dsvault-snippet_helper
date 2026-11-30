---
id: baca-file-besar-secara-chunking-sampling-baris-awal-atau-acak
title: Sample or Chunk Large CSV Files Safely
subtitle: Mengambil sampel baris awal, sampel acak, atau memproses file CSV berukuran besar per potongan (chunk) agar RAM tidak penuh.
type: helper
category: data-loading-io
stack: [python, pandas]
tags: [io, large-file, chunking, sampling, memory, csv]
assumptions:
  - "Use-case: Dipakai ketika ukuran file CSV mendekati atau melebihi kapasitas RAM laptop sehingga pd.read_csv() biasa membuat program crash atau melambat."
  - "Apa: Fungsi ini membaca file CSV besar secara bertahap (per chunk) lalu mengambil N baris pertama (head) atau sampel acak (random) dengan kapasitas memori terkendali."
  - "Kenapa: Membaca jutaan baris sekaligus ke memori sering memicu MemoryError; teknik chunking memungkinkan inspeksi skema dan pembuatan sampel tanpa memuat seluruh file sekaligus."
  - "Bagaimana: Tentukan jalur file CSV, jumlah baris sampel (n_rows), ukuran potongan per baca (chunksize), dan mode sampling ('head' atau 'random')."
notes: Pada mode 'random', setiap potongan diambil sampelnya secara proporsional lalu dikumpulkan hingga mencapai batas n_rows.
---

```python
from pathlib import Path  # Mengimpor Path untuk memastikan jalur file valid
import pandas as pd  # Mengimpor pandas untuk membaca dan menggabungkan potongan data


def sample_large_csv(  # Mendefinisikan fungsi pengambilan sampel dari file CSV berukuran besar
    file_path: str | Path,  # Lokasi file CSV besar yang akan dibaca
    n_rows: int = 10_000,  # Total maksimal baris sampel yang ingin diambil (default 10.000 baris)
    chunksize: int = 50_000,  # Jumlah baris yang dibaca ke memori dalam satu kali iterasi
    mode: str = "random",  # Pilihan metode sampling: 'head' (baris awal) atau 'random' (acak)
    random_state: int = 42,  # Seed acak agar hasil sampel random tetap konsisten
) -> pd.DataFrame:  # Mengembalikan DataFrame hasil penggabungan sampel
    if mode == "head":  # Memeriksa apakah mode pengambilan adalah baris paling awal
        return pd.read_csv(file_path, nrows=n_rows)  # Membaca langsung N baris pertama dan langsung mengembalikannya
    if mode != "random":  # Memvalidasi bahwa nilai mode selain 'head' haruslah 'random'
        raise ValueError("Parameter mode harus 'head' atau 'random'")  # Memberi peringatan jika nama mode salah
    sampled_chunks: list[pd.DataFrame] = []  # Menyiapkan list kosong untuk menampung potongan sampel
    collected = 0  # Menghitung total baris sampel yang sudah terkumpul sejauh ini
    for chunk in pd.read_csv(file_path, chunksize=chunksize):  # Membaca file CSV secara bertahap sebesar chunksize per iterasi
        take = min(len(chunk), max(1, int(chunksize * 0.1)), n_rows - collected)  # Menghitung jumlah baris yang akan diambil dari chunk saat ini
        sampled_chunks.append(chunk.sample(n=take, random_state=random_state))  # Mengambil sampel acak dari chunk dan menyimpannya ke list
        collected += take  # Menambahkan jumlah baris yang baru diambil ke penghitung total
        if collected >= n_rows:  # Mengecek apakah kuota sampel n_rows sudah terpenuhi
            break  # Menghentikan pembacaan sisa file lebih awal demi menghemat waktu
    return pd.concat(sampled_chunks, ignore_index=True) if sampled_chunks else pd.DataFrame()  # Menggabungkan seluruh potongan sampel menjadi satu DataFrame utuh
```
