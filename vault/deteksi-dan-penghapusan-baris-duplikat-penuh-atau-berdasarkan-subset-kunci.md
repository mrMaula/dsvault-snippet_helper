---
id: deteksi-dan-penghapusan-baris-duplikat-penuh-atau-berdasarkan-subset-kunci
title: Detect & Deduplicate Rows (Full Row or Key Subset)
subtitle: Mendeteksi jumlah baris duplikat dan menghapus duplikat berdasarkan seluruh kolom atau kolom kunci tertentu.
type: helper
category: data-cleaning-preprocessing
stack: [python, pandas]
tags: [duplicates, deduplicate, cleaning, keys, data-quality]
assumptions:
  - "Use-case: Dipakai saat data transaksi, log, atau hasil gabungan beberapa sumber memuat catatan ganda yang tidak diinginkan."
  - "Apa: Fungsi ini menghitung jumlah baris duplikat yang ditemukan lalu mengembalikan DataFrame bersih setelah baris duplikat dihapus sesuai aturan keep ('first', 'last', atau False)."
  - "Kenapa: Data ganda dapat menggelembungkan metrik agregasi (seperti total penjualan) atau membuat model terlalu sering melihat sampel yang sama."
  - "Bagaimana: Masukkan DataFrame, isi subset (list nama kolom kunci, misalnya ['order_id']) jika ingin mengecek berdasarkan kunci tertentu, dan pilih keep ('first' untuk menyimpan kemunculan pertama)."
notes: Mengembalikan tuple (df_bersih, jumlah_duplikat_terhapus) agar jumlah baris yang terbuang bisa langsung dicatat di log.
---

```python
import pandas as pd  # Mengimpor pandas untuk memeriksa dan menghapus baris duplikat


def remove_duplicates(  # Mendefinisikan fungsi penghapus baris duplikat pada DataFrame
    df: pd.DataFrame,  # DataFrame sumber yang akan dicek duplikasinya
    subset: list[str] | None = None,  # Daftar kolom acuan duplikasi; None berarti mengecek seluruh kolom
    keep: str | bool = "first",  # Menentukan baris mana yang dipertahankan: 'first', 'last', atau False
) -> tuple[pd.DataFrame, int]:  # Mengembalikan DataFrame bersih beserta jumlah baris duplikat yang dibuang
    dup_count = int(df.duplicated(subset=subset, keep=keep).sum())  # Menghitung total baris yang terdeteksi sebagai duplikat
    cleaned = df.drop_duplicates(subset=subset, keep=keep).copy()  # Menghapus baris duplikat dan membuat salinan DataFrame bersih
    return cleaned, dup_count  # Mengembalikan DataFrame bersih dan jumlah duplikat yang terhapus
```
