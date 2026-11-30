---
id: evaluasi-hasil-a-b-test-conversion-rate-lift-p-value-confidence-interval
title: Evaluate A/B Test Results (Conversion Rate, Lift, P-Value, Confidence Interval)
subtitle: Mengevaluasi hasil eksperimen A/B berbasis konversi dengan menghitung conversion rate tiap varian, relatif lift, p-value z-test, dan CI selisih konversi.
type: helper
category: statistics-experimentation
stack: [python, numpy, scipy]
tags:
  [statistics, ab-testing, conversion-rate, lift, p-value, confidence-interval]
assumptions:
  - "Use-case: Dipakai setelah eksperimen A/B selesai mengumpulkan data untuk menilai apakah varian treatment meningkatkan tingkat konversi secara signifikan secara statistik dan bermakna secara praktis."
  - "Apa: Fungsi ini menerima jumlah konversi dan total sampel untuk grup kontrol (A) dan perlakuan (B), lalu menghitung conversion rate masing-masing, relatif lift (%), p-value dua sisi, dan confidence interval selisih konversi."
  - "Kenapa: P-value kecil menunjukkan efek kemungkinan bukan kebetulan, sedangkan relatif lift dan CI selisih konversi membantu menilai seberapa besar dampak bisnisnya."
  - "Bagaimana: Masukkan conv_a, n_a (jumlah konversi dan total sampel kontrol) serta conv_b, n_b (jumlah konversi dan total sampel treatment), lalu atur alpha (default 0.05)."
notes: Relatif lift dihitung sebagai (rate_b - rate_a) / rate_a; jika rate_a sama dengan 0, relatif lift dikembalikan sebagai None agar tidak memicu pembagian nol.
---

```python
import math  # Mengimpor math untuk perhitungan akar kuadrat standard error
from scipy import stats  # Mengimpor scipy.stats untuk menghitung p-value dan kuantil normal baku


def evaluate_ab_test(  # Mendefinisikan fungsi evaluasi hasil eksperimen A/B metrik konversi
    conv_a: int,  # Jumlah kejadian sukses/konversi pada kelompok kontrol (A)
    n_a: int,  # Jumlah total sampel/pengguna pada kelompok kontrol (A)
    conv_b: int,  # Jumlah kejadian sukses/konversi pada kelompok perlakuan (B)
    n_b: int,  # Jumlah total sampel/pengguna pada kelompok perlakuan (B)
    alpha: float = 0.05,  # Tingkat signifikansi uji dua sisi (default 0.05 untuk 95% CI)
) -> dict:  # Mengembalikan dictionary ringkasan metrik dan signifikansi A/B test
    if n_a <= 0 or n_b <= 0:  # Memastikan jumlah sampel pada kedua kelompok lebih besar dari 0
        raise ValueError("n_a dan n_b harus lebih besar dari 0.")  # Melempar error jika jumlah sampel tidak valid
    rate_a = conv_a / n_a  # Menghitung conversion rate kelompok kontrol (A)
    rate_b = conv_b / n_b  # Menghitung conversion rate kelompok perlakuan (B)
    diff = rate_b - rate_a  # Menghitung selisih absolut conversion rate (B dikurangi A)
    rel_lift = ((rate_b - rate_a) / rate_a) if rate_a > 0 else None  # Menghitung relatif lift proporsional jika rate_a > 0
    p_pool = (conv_a + conv_b) / (n_a + n_b)  # Menghitung proporsi konversi gabungan di bawah hipotesis nol
    se_pool = math.sqrt(p_pool * (1.0 - p_pool) * (1.0 / n_a + 1.0 / n_b))  # Menghitung standard error gabungan untuk uji z dua proporsi
    if se_pool > 0:  # Memastikan standard error tidak nol sebelum menghitung z-score
        z_stat = diff / se_pool  # Menghitung statistik z dari selisih konversi dibagi standard error gabungan
        p_val = float(2.0 * (1.0 - stats.norm.cdf(abs(z_stat))))  # Menghitung p-value uji hipotesis dua sisi (two-sided)
    else:  # Jika tidak ada variasi konversi sama sekali (se_pool == 0)
        z_stat = 0.0  # Mengatur z_stat menjadi 0.0
        p_val = 1.0  # Mengatur p-value menjadi 1.0 (tidak ada bukti perbedaan)
    se_unpooled = math.sqrt((rate_a * (1.0 - rate_a)) / n_a + (rate_b * (1.0 - rate_b)) / n_b)  # Menghitung standard error tanpa pooling untuk interval kepercayaan selisih
    z_crit = float(stats.norm.ppf(1.0 - alpha / 2.0))  # Menghitung nilai kritis z untuk tingkat kepercayaan (1 - alpha)
    ci_lower = diff - z_crit * se_unpooled  # Menghitung batas bawah interval kepercayaan selisih konversi
    ci_upper = diff + z_crit * se_unpooled  # Menghitung batas atas interval kepercayaan selisih konversi
    return {  # Mengembalikan seluruh hasil evaluasi eksperimen A/B
        "rate_a": round(rate_a, 4),  # Conversion rate kelompok A
        "rate_b": round(rate_b, 4),  # Conversion rate kelompok B
        "abs_diff": round(diff, 4),  # Selisih absolut conversion rate (rate_b - rate_a)
        "relative_lift_pct": round(rel_lift * 100.0, 2) if rel_lift is not None else None,  # Persentase kenaikan/penurunan relatif terhadap kontrol
        "z_stat": round(z_stat, 4),  # Nilai statistik z
        "p_value": round(p_val, 6),  # Nilai p-value uji dua sisi
        "ci_lower": round(ci_lower, 4),  # Batas bawah confidence interval untuk selisih konversi
        "ci_upper": round(ci_upper, 4),  # Batas atas confidence interval untuk selisih konversi
        "significant": bool(p_val < alpha),  # True jika hasil berbeda secara signifikan pada taraf alpha
    }  # Menutup dictionary hasil evaluasi A/B test
```
