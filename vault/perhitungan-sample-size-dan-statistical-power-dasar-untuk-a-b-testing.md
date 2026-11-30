---
id: perhitungan-sample-size-dan-statistical-power-dasar-untuk-a-b-testing
title: Basic Sample Size & Statistical Power Calculation for A/B Testing
subtitle: Menghitung kebutuhan ukuran sampel per varian atau statistical power pada A/B test metrik proporsi/konversi sebelum eksperimen dijalankan.
type: helper
category: statistics-experimentation
stack: [python, numpy, scipy]
tags: [statistics, ab-testing, sample-size, statistical-power, experimentation]
assumptions:
  - "Use-case: Dipakai di tahap perencanaan A/B test (eksperimen dua varian kontrol vs perlakuan) untuk memperkirakan berapa banyak sampel per grup yang dibutuhkan agar efek nyata bisa terdeteksi."
  - "Apa: Menyediakan calc_ab_sample_size (menghitung jumlah sampel minimum per varian dari baseline rate dan target rate/lift) serta calc_ab_power (menghitung power eksperimen dari ukuran sampel yang tersedia)."
  - "Kenapa: Menjalankan A/B test dengan sampel terlalu sedikit membuat eksperimen berisiko gagal mendeteksi peningkatan nyata (underpowered), sedangkan sampel berlebihan membuang waktu dan eksposur pengguna."
  - "Bagaimana: Masukkan baseline_rate (proporsi konversi awal, mis. 0.10), target_rate (proporsi tujuan, mis. 0.12), alpha (default 0.05), dan power (default 0.80)."
notes: Perhitungan ini memakai pendekatan uji proporsi dua sisi (two-sided z-test) dengan alokasi ukuran sampel sama besar antara kelompok kontrol dan treatment.
---

```python
import math  # Mengimpor math untuk pembulatan ke atas jumlah sampel (ceil) dan operasi akar kuadrat
import numpy as np  # Mengimpor numpy untuk perhitungan numerik standar deviasi gabungan
from scipy import stats  # Mengimpor scipy.stats untuk nilai kuantil distribusi normal baku (ppf dan cdf)


def calc_ab_sample_size(  # Mendefinisikan fungsi penghitung ukuran sampel minimum per varian pada A/B test proporsi
    baseline_rate: float,  # Tingkat konversi/proporsi kelompok kontrol (nilai antara 0 dan 1, mis. 0.10)
    target_rate: float,  # Tingkat konversi/proporsi target pada kelompok perlakuan (mis. 0.12)
    alpha: float = 0.05,  # Tingkat signifikansi dua sisi (default 0.05)
    power: float = 0.80,  # Target statistical power / probabilitas mendeteksi efek nyata (default 0.80)
) -> int:  # Mengembalikan jumlah sampel minimum yang dibutuhkan per kelompok (dibulatkan ke atas)
    if not (0.0 < baseline_rate < 1.0) or not (0.0 < target_rate < 1.0):  # Memastikan kedua proporsi berada di rentang terbuka (0, 1)
        raise ValueError("baseline_rate dan target_rate harus berada di antara 0 dan 1.")  # Melempar error jika proporsi tidak valid
    if baseline_rate == target_rate:  # Jika tidak ada perbedaan proporsi yang ingin dideteksi (effect size = 0)
        raise ValueError("baseline_rate dan target_rate tidak boleh sama.")  # Melempar error karena ukuran sampel tidak terdefinisi untuk efek 0
    z_alpha = float(stats.norm.ppf(1.0 - alpha / 2.0))  # Menghitung nilai kritis Z dua sisi berdasarkan alpha
    z_beta = float(stats.norm.ppf(power))  # Menghitung nilai Z terkait target power (1 - beta)
    p_pooled = 0.5 * (baseline_rate + target_rate)  # Menghitung proporsi gabungan di bawah hipotesis nol
    term1 = z_alpha * math.sqrt(2.0 * p_pooled * (1.0 - p_pooled))  # Komponen varians di bawah hipotesis nol (tanpa perbedaan)
    term2 = z_beta * math.sqrt(  # Komponen varians di bawah hipotesis alternatif (ada perbedaan nyata)
        baseline_rate * (1.0 - baseline_rate) + target_rate * (1.0 - target_rate)  # Menjumlahkan varians masing-masing kelompok
    )  # Menutup perhitungan term2
    diff = abs(target_rate - baseline_rate)  # Menghitung besar selisih proporsi (minimum detectable effect absolut)
    n_per_group = ((term1 + term2) / diff) ** 2  # Menghitung jumlah sampel per varian menggunakan rumus z-test dua proporsi
    return int(math.ceil(n_per_group))  # Membulatkan ke atas ke bilangan bulat terdekat agar ukuran sampel mencukupi


def calc_ab_power(  # Mendefinisikan fungsi penghitung statistical power dari ukuran sampel yang diketahui
    n_per_group: int,  # Jumlah sampel pada tiap kelompok (kontrol dan treatment)
    baseline_rate: float,  # Proporsi dasar pada kelompok kontrol
    target_rate: float,  # Proporsi target pada kelompok perlakuan
    alpha: float = 0.05,  # Tingkat signifikansi dua sisi (default 0.05)
) -> float:  # Mengembalikan nilai statistical power antara 0.0 dan 1.0
    if n_per_group <= 0:  # Memastikan jumlah sampel per kelompok positif
        raise ValueError("n_per_group harus lebih besar dari 0.")  # Melempar error jika jumlah sampel tidak valid
    z_alpha = float(stats.norm.ppf(1.0 - alpha / 2.0))  # Nilai kritis Z dua sisi pada taraf alpha
    p_pooled = 0.5 * (baseline_rate + target_rate)  # Proporsi gabungan di bawah hipotesis nol
    se_null = math.sqrt(2.0 * p_pooled * (1.0 - p_pooled) / n_per_group)  # Standard error selisih proporsi di bawah hipotesis nol
    se_alt = math.sqrt(  # Standard error selisih proporsi di bawah hipotesis alternatif
        (baseline_rate * (1.0 - baseline_rate) + target_rate * (1.0 - target_rate)) / n_per_group  # Varians selisih dibagi n_per_group
    )  # Menutup perhitungan se_alt
    diff = abs(target_rate - baseline_rate)  # Selisih absolut antara target_rate dan baseline_rate
    z_crit = z_alpha * se_null  # Batas kritis selisih proporsi untuk menolak hipotesis nol
    power_val = 1.0 - float(stats.norm.cdf((z_crit - diff) / se_alt)) + float(stats.norm.cdf((-z_crit - diff) / se_alt))  # Menghitung probabilitas penolakan H0 dua sisi
    return round(float(np.clip(power_val, 0.0, 1.0)), 4)  # Membatasi nilai power ke rentang [0, 1] dan membulatkannya ke 4 desimal
```
