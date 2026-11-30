---
id: timer-profiler-eksekusi-blok-kode-atau-fungsi
title: Execution Timer / Profiler for Code Blocks or Functions
subtitle: Mengukur waktu eksekusi blok kode menggunakan context manager atau waktu eksekusi fungsi menggunakan decorator sederhana.
type: helper
category: reproducibility-workflow
stack: [python]
tags: [timer, profiler, benchmark, performance, decorator, context-manager]
assumptions:
  - "Use-case: Dipakai saat membandingkan kecepatan baca data, feature engineering, atau pelatihan model agar bottleneck waktu eksekusi mudah teridentifikasi."
  - "Apa: Menyediakan context manager timer_block(label) untuk mengukur blok kode apa pun, serta decorator timed_fn untuk mencetak durasi tiap pemanggilan fungsi."
  - "Kenapa: Mengukur waktu secara manual dengan variabel start/end berulang di banyak tempat membuat kode kotor dan rawan lupa dicetak."
  - 'Bagaimana: Bungkus blok kode dengan ''with timer_block("load_data"):'' atau pasang ''@timed_fn'' di atas definisi fungsi yang ingin dipantau durasinya.'
notes: Menggunakan time.perf_counter() karena memberikan resolusi waktu monotonic yang presisi untuk pengukuran durasi kode.
---

```python
import time  # Mengimpor modul time untuk pengukuran durasi eksekusi berpresisi tinggi
from contextlib import contextmanager  # Mengimpor contextmanager untuk membuat blok 'with' kustom
from functools import wraps  # Mengimpor wraps agar metadata fungsi asli tetap terjaga saat memakai decorator


@contextmanager  # Menjadikan fungsi generator ini sebagai context manager ('with timer_block(...)')
def timer_block(label: str = "block"):  # Mendefinisikan pengukur waktu untuk blok kode tertentu
    start = time.perf_counter()  # Mencatat waktu mulai sebelum blok kode di dalam 'with' dijalankan
    try:  # Memastikan waktu tetap dicetak meskipun terjadi exception di dalam blok kode
        yield  # Menyerahkan kendali eksekusi ke blok kode di dalam 'with'
    finally:  # Blok yang selalu dijalankan setelah blok 'with' selesai atau gagal
        elapsed = time.perf_counter() - start  # Menghitung selisih waktu eksekusi dalam detik
        print(f"[TIMER] {label}: {elapsed:.4f}s")  # Mencetak label blok dan durasi eksekusinya ke konsol


def timed_fn(fn):  # Mendefinisikan decorator sederhana untuk mengukur durasi eksekusi fungsi
    @wraps(fn)  # Menyalin nama, docstring, dan atribut fungsi asli ke fungsi pembungkus
    def wrapper(*args, **kwargs):  # Fungsi pembungkus yang menerima argumen posisi dan keyword apa pun
        start = time.perf_counter()  # Mencatat waktu mulai sebelum fungsi asli dijalankan
        try:  # Menjalankan fungsi asli dan menangkap nilai kembaliannya
            return fn(*args, **kwargs)  # Memanggil fungsi asli dengan argumen yang diteruskan
        finally:  # Selalu mencatat durasi setelah fungsi selesai dieksekusi
            elapsed = time.perf_counter() - start  # Menghitung total waktu eksekusi fungsi dalam detik
            print(f"[TIMER] {fn.__qualname__}: {elapsed:.4f}s")  # Mencetak nama fungsi dan durasi eksekusinya
    return wrapper  # Mengembalikan fungsi pembungkus yang sudah dilengkapi timer
```
