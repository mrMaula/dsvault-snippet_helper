---
id: ekspor-hasil-prediksi-atau-ringkasan-evaluasi-ke-format-csv-json-excel
title: Export Predictions & Evaluation Summary to CSV, JSON, or Excel
subtitle: Mengekspor tabel hasil prediksi model atau ringkasan metrik evaluasi ke format CSV, JSON, atau Excel secara rapi.
type: helper
category: data-loading-io
stack: [python, pandas]
tags: [io, export, predictions, evaluation, csv, json, excel]
assumptions:
  - "Use-case: Dipakai setelah tahap evaluasi atau inferensi model untuk menyimpan hasil prediksi beserta laporan metrik agar bisa dibagikan ke tim atau diarsipkan."
  - "Apa: Fungsi ini menerima hasil prediksi (DataFrame) dan/atau kamus metrik evaluasi (dict), lalu mengekspornya ke file .csv, .json, atau .xlsx (dengan sheet terpisah jika Excel)."
  - "Kenapa: Menstandarkan format output eksperimen agar mudah dibaca manusia (Excel/CSV) maupun diproses ulang oleh sistem lain (JSON)."
  - "Bagaimana: Berikan minimal salah satu dari predictions_df atau metrics_dict, lalu tentukan jalur output_path dengan ekstensi .csv, .json, atau .xlsx."
notes: Jika format tujuan adalah .csv atau .json dan keduanya diisi, file utama menyimpan predictions_df sedangkan metrik disimpan dengan akhiran _metrics.json.
---

```python
import json  # Mengimpor modul json bawaan untuk menulis ringkasan metrik terstruktur
from pathlib import Path  # Mengimpor Path untuk mengatur jalur file dan ekstensi
from typing import Any  # Mengimpor Any untuk tipe nilai metrik yang beragam
import pandas as pd  # Mengimpor pandas untuk ekspor tabel prediksi dan Excel


def export_results(  # Mendefinisikan fungsi ekspor hasil prediksi dan metrik evaluasi
    output_path: str | Path,  # Lokasi berkas keluaran (.csv, .json, atau .xlsx)
    predictions_df: pd.DataFrame | None = None,  # Tabel opsional berisi ID baris, label asli, dan hasil prediksi
    metrics_dict: dict[str, Any] | None = None,  # Kamus opsional berisi nama metrik evaluasi dan nilainya
) -> Path:  # Mengembalikan objek Path dari berkas utama yang dihasilkan
    if predictions_df is None and metrics_dict is None:  # Memastikan minimal ada satu data yang diberikan untuk diekspor
        raise ValueError("Isi minimal predictions_df atau metrics_dict")  # Menghentikan eksekusi jika kedua input kosong
    path = Path(output_path)  # Mengonversi jalur output menjadi objek Path
    path.parent.mkdir(parents=True, exist_ok=True)  # Membuat folder induk secara otomatis jika belum tersedia
    ext = path.suffix.lower()  # Mengambil ekstensi berkas dalam huruf kecil
    if ext == ".xlsx":  # Jika tujuan ekspor adalah workbook Excel
        with pd.ExcelWriter(path) as writer:  # Membuka penulis Excel yang mendukung banyak sheet
            if predictions_df is not None:  # Jika tabel prediksi tersedia
                predictions_df.to_excel(writer, sheet_name="predictions", index=False)  # Menulis prediksi ke sheet 'predictions'
            if metrics_dict is not None:  # Jika kamus metrik evaluasi tersedia
                metrics_df = pd.DataFrame(list(metrics_dict.items()), columns=["metric", "value"])  # Mengubah dictionary metrik menjadi tabel 2 kolom
                metrics_df.to_excel(writer, sheet_name="metrics", index=False)  # Menulis tabel metrik ke sheet 'metrics'
    elif ext == ".csv":  # Jika tujuan ekspor adalah berkas CSV
        if predictions_df is not None:  # Jika tabel prediksi tersedia
            predictions_df.to_csv(path, index=False)  # Menyimpan tabel prediksi ke file CSV utama
        if metrics_dict is not None:  # Jika kamus metrik tersedia
            metrics_path = path.with_name(f"{path.stem}_metrics.json")  # Menyiapkan nama file JSON pendamping untuk metrik
            metrics_path.write_text(json.dumps(metrics_dict, indent=2), encoding="utf-8")  # Menyimpan metrik dalam format JSON rapi
    elif ext == ".json":  # Jika tujuan ekspor adalah berkas JSON tunggal
        payload: dict[str, Any] = {}  # Menyiapkan dictionary gabungan untuk isi JSON
        if metrics_dict is not None:  # Jika metrik evaluasi tersedia
            payload["metrics"] = metrics_dict  # Memasukkan bagian metrik ke dalam JSON
        if predictions_df is not None:  # Jika tabel prediksi tersedia
            payload["predictions"] = predictions_df.to_dict(orient="records")  # Mengonversi setiap baris DataFrame menjadi list of dict
        path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")  # Menulis seluruh payload ke berkas JSON
    else:  # Menangani ekstensi berkas yang tidak didukung
        raise ValueError(f"Format ekspor tidak didukung: {ext}")  # Memberi pesan error bahwa ekstensi harus .csv, .json, atau .xlsx
    return path  # Mengembalikan objek Path dari berkas output utama
```
