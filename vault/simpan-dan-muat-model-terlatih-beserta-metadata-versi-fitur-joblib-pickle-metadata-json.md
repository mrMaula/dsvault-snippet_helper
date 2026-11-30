---
id: simpan-dan-muat-model-terlatih-beserta-metadata-versi-fitur-joblib-pickle-metadata-json
title: Save & Load Trained Model with Version & Feature Metadata (Joblib + JSON)
subtitle: Menyimpan model/pipeline terlatih ke file joblib beserta metadata nama fitur dan informasi versi dalam file JSON pendamping.
type: helper
category: modeling-baseline
stack: [python, joblib]
tags:
  [serialization, joblib, model-persistence, metadata, versioning, deployment]
assumptions:
  - "Use-case: Dipakai setelah melatih dan memilih model terbaik agar model bisa dimuat kembali untuk evaluasi atau inferensi tanpa harus melatih ulang dari nol."
  - "Apa: Menyediakan save_model_artifact (menyimpan model ke .joblib dan metadata ke .json) serta load_model_artifact (memuat kembali model dan metadata-nya)."
  - "Kenapa: Menyimpan file model saja tanpa mencatat daftar fitur input atau versi sering memicu error saat kolom data baru tidak cocok atau versi library berubah."
  - "Bagaimana: Panggil save_model_artifact(model, model_path, feature_cols=list(X_train.columns), extra_meta={...}), lalu muat kembali dengan load_model_artifact(model_path)."
notes: Pastikan versi Python dan library utama (seperti scikit-learn) di lingkungan saat memuat model tidak terpaut terlalu jauh dari saat model disimpan.
---

```python
import json  # Mengimpor json untuk menyimpan metadata fitur dan informasi versi model
import platform  # Mengimpor platform untuk mencatat versi Python dan sistem operasi
from datetime import datetime, timezone  # Mengimpor datetime untuk merekam waktu penyimpanan model dalam UTC
from pathlib import Path  # Mengimpor Path untuk mengatur lokasi file model dan metadata
from typing import Any  # Mengimpor Any untuk nilai metadata tambahan yang fleksibel
import joblib  # Mengimpor joblib yang efisien untuk menyimpan objek estimator/pipeline scikit-learn


def save_model_artifact(  # Mendefinisikan fungsi penyimpan model terlatih beserta metadata JSON
    model: Any,  # Objek model atau Pipeline terlatih yang akan disimpan
    model_path: str | Path,  # Lokasi file keluaran model (disarankan berakhiran .joblib)
    feature_cols: list[str] | None = None,  # Daftar urutan nama kolom fitur yang diharapkan saat inferensi
    extra_meta: dict[str, Any] | None = None,  # Metadata tambahan opsional (misalnya versi model, metrik validasi, atau catatan)
) -> tuple[Path, Path]:  # Mengembalikan (path_model, path_metadata_json)
    m_path = Path(model_path)  # Mengonversi jalur model menjadi objek Path
    m_path.parent.mkdir(parents=True, exist_ok=True)  # Membuat folder tujuan secara otomatis jika belum ada
    joblib.dump(model, m_path)  # Menyimpan objek model/pipeline terlatih ke disk menggunakan joblib
    meta_payload: dict[str, Any] = {  # Menyusun struktur dictionary metadata pendamping
        "saved_at_utc": datetime.now(timezone.utc).isoformat(),  # Mencatat timestamp penyimpanan dalam format ISO UTC
        "model_class": f"{type(model).__module__}.{type(model).__qualname__}",  # Mencatat nama kelas model/pipeline yang disimpan
        "python_version": platform.python_version(),  # Mencatat versi Python saat penyimpanan
        "feature_cols": list(feature_cols) if feature_cols is not None else [],  # Menyimpan daftar nama fitur input secara berurutan
    }  # Menutup dictionary metadata dasar
    if extra_meta:  # Jika ada metadata tambahan dari pengguna
        meta_payload["extra"] = extra_meta  # Memasukkan informasi tambahan ke dalam kunci 'extra'
    meta_path = m_path.with_suffix(".json")  # Menentukan nama file metadata JSON dengan nama dasar yang sama
    meta_path.write_text(json.dumps(meta_payload, indent=2, default=str), encoding="utf-8")  # Menulis metadata ke file JSON dengan format rapi
    return m_path, meta_path  # Mengembalikan path file model dan path file metadata JSON


def load_model_artifact(model_path: str | Path) -> tuple[Any, dict[str, Any]]:  # Mendefinisikan fungsi pemuat model dan metadata JSON-nya
    m_path = Path(model_path)  # Mengonversi jalur model menjadi objek Path
    if not m_path.exists():  # Memeriksa apakah file model tersedia di disk
        raise FileNotFoundError(f"File model tidak ditemukan: {m_path}")  # Melempar error jika file model tidak ada
    model = joblib.load(m_path)  # Memuat kembali objek model/pipeline dari file joblib
    meta_path = m_path.with_suffix(".json")  # Mencari file metadata JSON pendamping dengan nama yang sama
    metadata = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}  # Membaca metadata jika file JSON ada, atau dict kosong jika tidak ada
    return model, metadata  # Mengembalikan (model, metadata)
```
