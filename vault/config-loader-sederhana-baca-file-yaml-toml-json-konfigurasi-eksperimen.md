---
id: config-loader-sederhana-baca-file-yaml-toml-json-konfigurasi-eksperimen
title: Simple Experiment Config Loader (YAML, TOML, or JSON)
subtitle: Membaca file konfigurasi eksperimen berformat YAML, TOML, atau JSON ke dalam dictionary Python secara konsisten.
type: helper
category: reproducibility-workflow
stack: [python, yaml, tomllib, json]
tags: [config, yaml, toml, json, reproducibility, workflow]
assumptions:
  - "Use-case: Dipakai agar parameter eksperimen (seperti path data, random seed, nama model, atau hyperparameter) tersimpan rapi di file konfigurasi terpisah alih-alih di-hardcode di kode."
  - "Apa: Fungsi ini mendeteksi ekstensi file konfigurasi (.json, .toml, atau .yaml/.yml) lalu memuat isinya menjadi dictionary Python."
  - "Kenapa: Memisahkan konfigurasi dari kode memudahkan pengarsipan pengaturan tiap eksperimen dan mengurangi risiko salah ubah nilai di banyak tempat."
  - "Bagaimana: Arahkan load_config(config_path) ke file .json, .toml, atau .yaml/.yml yang valid. Untuk format YAML, pastikan paket PyYAML (yaml) sudah terpasang."
notes: Dukungan file .toml menggunakan modul bawaan tomllib (tersedia pada Python 3.11+).
---

```python
import json  # Mengimpor json untuk membaca file konfigurasi berformat JSON
import tomllib  # Mengimpor tomllib bawaan Python untuk membaca file konfigurasi berformat TOML
from pathlib import Path  # Mengimpor Path untuk memeriksa keberadaan file dan membaca ekstensinya
from typing import Any  # Mengimpor Any untuk nilai konfigurasi yang bertipe beragam


def load_config(config_path: str | Path) -> dict[str, Any]:  # Mendefinisikan fungsi pembaca file konfigurasi YAML, TOML, atau JSON
    path = Path(config_path)  # Mengonversi jalur konfigurasi menjadi objek Path
    if not path.exists():  # Memeriksa apakah file konfigurasi benar-benar ada
        raise FileNotFoundError(f"File konfigurasi tidak ditemukan: {path}")  # Melempar error jika file tidak ditemukan
    ext = path.suffix.lower()  # Mengambil ekstensi file dalam huruf kecil
    if ext == ".json":  # Jika konfigurasi berformat JSON
        return json.loads(path.read_text(encoding="utf-8"))  # Membaca dan mengurai teks JSON menjadi dictionary
    if ext == ".toml":  # Jika konfigurasi berformat TOML
        with path.open("rb") as f:  # Membuka file TOML dalam mode binary sesuai spesifikasi tomllib
            return tomllib.load(f)  # Mengurai isi file TOML menjadi dictionary
    if ext in {".yaml", ".yml"}:  # Jika konfigurasi berformat YAML
        import yaml  # Mengimpor PyYAML hanya ketika file YAML dibaca
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))  # Memuat YAML dengan safe_load demi keamanan eksekusi
        return loaded if isinstance(loaded, dict) else {}  # Mengembalikan dictionary (atau dict kosong jika file YAML kosong)
    raise ValueError(f"Format file konfigurasi tidak didukung: '{ext}'")  # Melempar error jika ekstensi file tidak dikenali
```
