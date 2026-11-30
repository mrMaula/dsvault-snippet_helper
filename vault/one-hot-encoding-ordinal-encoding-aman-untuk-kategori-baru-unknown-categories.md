---
id: one-hot-encoding-ordinal-encoding-aman-untuk-kategori-baru-unknown-categories
title: Safe One-Hot & Ordinal Encoding for Unknown Categories
subtitle: Membuat encoder One-Hot atau Ordinal yang aman saat menjumpai kategori baru yang belum ada pada data latih.
type: helper
category: feature-engineering-pipeline
stack: [python, scikit-learn]
tags:
  [encoding, one-hot-encoder, ordinal-encoder, unknown-categories, categorical]
assumptions:
  - "Use-case: Dipakai saat mengubah kolom kategorikal menjadi angka untuk model ML, terutama ketika data uji atau data produksi berpotensi memunculkan kategori baru."
  - "Apa: Fungsi ini membuat OneHotEncoder atau OrdinalEncoder dengan pengaturan penanganan kategori tak dikenal (unknown) agar tidak memunculkan error saat transform."
  - "Kenapa: Secara bawaan, beberapa encoder di scikit-learn dapat melempar ValueError bila menemukan nilai kategori baru saat fase evaluasi atau inferensi."
  - "Bagaimana: Pilih kind='onehot' atau 'ordinal', lalu pasangkan ke DataFrame/kolom kategorikal dengan memanggil .fit() pada data train saja sebelum .transform() pada data validasi/test."
notes: Pada mode 'ordinal', kategori baru diberi nilai khusus (-1 secara default) agar tetap teridentifikasi sebagai kategori tak dikenal.
---

```python
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder  # Mengimpor OneHotEncoder dan OrdinalEncoder dari scikit-learn


def build_safe_encoder(  # Mendefinisikan fungsi pembuat encoder kategorikal yang aman terhadap kategori baru
    kind: str = "onehot",  # Jenis encoding: 'onehot' atau 'ordinal'
    unknown_value: float = -1.0,  # Nilai pengganti kategori baru jika memakai mode 'ordinal'
):  # Mengembalikan instance encoder yang sudah dikonfigurasi
    mode = kind.lower().strip()  # Menormalkan pilihan jenis encoder menjadi huruf kecil
    if mode == "onehot":  # Jika memilih One-Hot Encoding (membuat kolom biner per kategori)
        return OneHotEncoder(  # Membuat instance OneHotEncoder
            handle_unknown="ignore",  # Mengabaikan/mengisi nol semua kolom one-hot jika muncul kategori baru saat transform
            sparse_output=False,  # Mengembalikan array dense biasa agar mudah dibaca atau digabung
        )  # Menutup konfigurasi OneHotEncoder
    if mode == "ordinal":  # Jika memilih Ordinal Encoding (memetakan tiap kategori ke angka bulat)
        return OrdinalEncoder(  # Membuat instance OrdinalEncoder
            handle_unknown="use_encoded_value",  # Menggunakan nilai khusus alih-alih melempar error saat ada kategori baru
            unknown_value=unknown_value,  # Menetapkan nilai angka khusus untuk kategori yang belum terlihat saat fit
        )  # Menutup konfigurasi OrdinalEncoder
    raise ValueError(f"Jenis encoder tidak didukung: '{kind}'")  # Melempar error jika kind bukan 'onehot' atau 'ordinal'
```
