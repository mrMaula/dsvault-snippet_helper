---
id: cek-versi-package-environment-penting-sebelum-menjalankan-eksperimen
title: Check Key Package & Environment Versions Before Running Experiments
subtitle: Memeriksa versi Python, sistem operasi, dan daftar package penting sebelum eksperimen dijalankan agar lingkungan kerja terdokumentasi jelas.
type: helper
category: reproducibility-workflow
stack: [python, importlib-metadata]
tags: [environment, versions, reproducibility, diagnostics, packages]
assumptions:
  - "Use-case: Dipakai di awal notebook atau skrip eksperimen untuk memverifikasi versi library utama (seperti pandas, numpy, scikit-learn) dan mencatat informasi environment."
  - "Apa: Fungsi ini mengambil versi Python, platform OS, serta versi terpasang dari daftar nama package yang diminta (menandai 'NOT INSTALLED' bila belum terpasang)."
  - "Kenapa: Perbedaan versi library antar-mesin atau antar-waktu sering menjadi penyebab perbedaan hasil atau error API tak terduga."
  - "Bagaimana: Panggil check_environment([pandas, numpy, scikit-learn]) lalu cetak atau simpan dictionary hasilnya ke log eksperimen."
notes: Menggunakan importlib.metadata.version() sehingga akurat membaca versi package yang terpasang di environment aktif.
---

```python
import platform  # Mengimpor platform untuk mengambil informasi versi Python dan sistem operasi
from importlib.metadata import PackageNotFoundError, version  # Mengimpor helper standar untuk membaca versi package terpasang


def check_environment(  # Mendefinisikan fungsi pengecek versi Python, OS, dan daftar package penting
    packages: list[str] | tuple[str, ...] = ("numpy", "pandas", "scipy", "scikit-learn"),  # Daftar nama package yang ingin dicek versinya
) -> dict[str, str]:  # Mengembalikan dictionary berisi informasi lingkungan dan versi tiap package
    info: dict[str, str] = {  # Menyiapkan dictionary awal berisi informasi runtime dan OS
        "python": platform.python_version(),  # Mencatat versi interpreter Python aktif
        "platform": platform.platform(),  # Mencatat deskripsi sistem operasi dan arsitektur mesin
    }  # Menutup dictionary informasi dasar
    for pkg in packages:  # Melakukan iterasi pada setiap nama package yang diminta
        try:  # Mencoba membaca versi package dari metadata environment aktif
            info[pkg] = version(pkg)  # Menyimpan nomor versi package jika ditemukan
        except PackageNotFoundError:  # Menangani kasus jika package belum terpasang di environment
            info[pkg] = "NOT INSTALLED"  # Menandai package sebagai belum terpasang tanpa menghentikan skrip
    return info  # Mengembalikan dictionary ringkasan versi environment dan package
```
