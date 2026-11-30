---
id: deteksi-kebocoran-anomali-awal-kolom-konstan-1-nilai-unik-id-unik-per-baris-kolom-target-mirip-fitur
title: Early Leakage & Anomaly Check (Constant Columns, Unique IDs, Target-Like Features)
subtitle: Mendeteksi anomali awal pada dataset seperti kolom bernilai konstan, kolom ID unik tiap baris, dan fitur yang sangat mirip dengan target.
type: helper
category: exploratory-data-analysis
stack: [python, pandas, numpy]
tags: [eda, leakage, anomalies, constant-columns, unique-id, features]
assumptions:
  - "Use-case: Dipakai sebelum feature selection atau pelatihan model untuk menyaring kolom yang tidak informatif atau berpotensi memicu kebocoran data (data leakage)."
  - "Apa: Fungsi ini memeriksa tiap kolom untuk menemukan kolom konstan (<= 1 nilai unik), kolom dengan rasio keunikan sangat tinggi (mirip ID/key), serta fitur numerik yang korelasinya sangat tinggi terhadap target."
  - "Kenapa: Kolom konstan tidak memberi sinyal pembeda bagi model, kolom ID unik dapat memicu overfitting/hafalan baris, dan fitur yang terlalu berkorelasi dengan target sering menandakan kebocoran informasi masa depan atau turunan langsung target."
  - "Bagaimana: Masukkan DataFrame; jika sudah ada kolom target, isi parameter target_col untuk mengecek korelasi fitur numerik terhadap target serta ambang batasnya lewat corr_threshold."
notes: Temuan korelasi tinggi atau rasio keunikan tinggi adalah sinyal peringatan awal untuk ditinjau domain-nya, bukan aturan hapus otomatis tanpa pemeriksaan.
---

```python
import pandas as pd  # Mengimpor pandas untuk memeriksa keunikan dan korelasi kolom pada DataFrame


def detect_early_anomalies(  # Mendefinisikan fungsi deteksi awal kolom konstan, ID unik, dan potensi leakage
    df: pd.DataFrame,  # DataFrame input yang akan diperiksa
    target_col: str | None = None,  # Nama kolom target opsional untuk mengecek korelasi fitur terhadap target
    unique_ratio_thresh: float = 0.98,  # Batas rasio (nunique / jumlah baris) untuk menandai kolom mirip ID unik
    corr_threshold: float = 0.9,  # Batas korelasi absolut fitur numerik terhadap target numerik
) -> dict[str, list | pd.DataFrame]:  # Mengembalikan ringkasan kolom konstan, kandidat ID, dan fitur berkorelasi tinggi dengan target
    n_rows = len(df)  # Mengambil jumlah total baris pada DataFrame
    constant_cols: list[str] = []  # Menyiapkan list nama kolom yang nilainya konstan atau kosong semua
    high_unique_cols: list[str] = []  # Menyiapkan list nama kolom yang hampir setiap barisnya unik (seperti ID)
    for col in df.columns:  # Melakukan iterasi pada setiap kolom di DataFrame
        nunique = int(df[col].nunique(dropna=True))  # Menghitung jumlah nilai unik tanpa menyertakan nilai kosong
        if nunique <= 1:  # Jika hanya ada 0 atau 1 nilai unik pada kolom tersebut
            constant_cols.append(col)  # Menambahkan nama kolom ke daftar kolom konstan
        elif n_rows > 0 and (nunique / n_rows) >= unique_ratio_thresh:  # Mengecek apakah proporsi nilai unik melampaui ambang batas
            high_unique_cols.append(col)  # Menambahkan nama kolom ke daftar kandidat ID unik
    target_corr_df = pd.DataFrame(columns=["feature", "target_corr", "abs_corr"])  # Menyiapkan tabel kosong default untuk korelasi target
    if target_col is not None and target_col in df.columns:  # Mengecek apakah target_col diberikan dan tersedia di DataFrame
        if pd.api.types.is_numeric_dtype(df[target_col]):  # Memastikan kolom target bertipe numerik agar bisa dihitung korelasinya
            num_df = df.select_dtypes(include="number")  # Mengambil seluruh kolom bertipe numerik pada DataFrame
            rows = []  # Menyiapkan list untuk menyimpan pasangan fitur dan korelasinya terhadap target
            for col in num_df.columns:  # Melakukan iterasi pada setiap kolom numerik
                if col == target_col:  # Melewati kolom target itu sendiri agar tidak membandingkan target dengan dirinya sendiri
                    continue  # Lanjut ke kolom numerik berikutnya
                corr_val = num_df[col].corr(num_df[target_col])  # Menghitung korelasi Pearson antara fitur dan target
                if pd.notna(corr_val) and abs(corr_val) >= corr_threshold:  # Mengecek apakah korelasi valid dan melewati ambang batas
                    rows.append({  # Mencatat fitur berpotensi leakage ke dalam list
                        "feature": col,  # Nama kolom fitur numerik
                        "target_corr": round(float(corr_val), 4),  # Nilai korelasi terhadap target (dibulatkan 4 desimal)
                        "abs_corr": round(float(abs(corr_val)), 4),  # Nilai absolut korelasi untuk keperluan pengurutan
                    })  # Menutup dictionary fitur
            if rows:  # Jika ada fitur yang memenuhi ambang korelasi
                target_corr_df = pd.DataFrame(rows).sort_values(by="abs_corr", ascending=False).reset_index(drop=True)  # Mengurutkan dari korelasi tertinggi
    return {  # Mengembalikan hasil pemeriksaan anomali dan potensi kebocoran data
        "constant_cols": constant_cols,  # Daftar kolom konstan
        "high_unique_cols": high_unique_cols,  # Daftar kolom dengan keunikan sangat tinggi (mirip ID)
        "high_target_corr": target_corr_df,  # Tabel fitur numerik dengan korelasi tinggi terhadap target
    }  # Menutup dictionary hasil
```
