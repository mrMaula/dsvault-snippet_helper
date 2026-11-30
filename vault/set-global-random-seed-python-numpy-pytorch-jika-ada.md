---
id: set-global-random-seed-python-numpy-pytorch-jika-ada
title: Set Global Random Seed (Python, NumPy, and PyTorch if Available)
subtitle: Mengatur random seed global untuk modul bawaan Python, NumPy, dan PyTorch (jika terpasang) agar eksperimen lebih mudah direplikasi.
type: helper
category: reproducibility-workflow
stack: [python, numpy, pytorch]
tags: [reproducibility, seed, random, numpy, pytorch, workflow]
assumptions:
  - "Use-case: Dipakai di bagian paling awal skrip eksperimen, split data, atau pelatihan model agar hasil acak tetap konsisten saat dijalankan ulang."
  - "Apa: Fungsi ini menetapkan seed pada modul random bawaan Python, PYTHONHASHSEED, NumPy, dan PyTorch (termasuk CUDA jika tersedia) secara aman."
  - "Kenapa: Tanpa seed yang konsisten, perubahan kecil pada urutan sampling, inisialisasi bobot, atau pengacakan data bisa menyulitkan perbandingan antar-eksperimen."
  - "Bagaimana: Panggil set_global_seed(42) di awal skrip utama sebelum melakukan operasi acak apa pun."
notes: Menetapkan seed membantu reproduksibilitas, namun beberapa operasi paralel/GPU tertentu masih bisa memiliki variasi kecil jika mode deterministik tidak diaktifkan.
---

```python
import os  # Mengimpor os untuk mengatur variabel lingkungan PYTHONHASHSEED
import random  # Mengimpor modul random bawaan Python
import numpy as np  # Mengimpor numpy untuk mengontrol generator angka acak NumPy


def set_global_seed(seed: int = 42) -> int:  # Mendefinisikan fungsi pengatur seed global lintas library
    os.environ["PYTHONHASHSEED"] = str(seed)  # Mengunci seed hash string Python antar-proses bila diatur sebelum interpreter mulai
    random.seed(seed)  # Menetapkan seed pada generator acak bawaan Python
    np.random.seed(seed)  # Menetapkan seed pada generator acak global NumPy
    try:  # Mencoba mengatur seed PyTorch secara aman jika library torch terpasang
        import torch  # Mengimpor torch hanya jika tersedia di lingkungan
        torch.manual_seed(seed)  # Menetapkan seed CPU/umum pada PyTorch
        if torch.cuda.is_available():  # Mengecek apakah GPU NVIDIA (CUDA) tersedia
            torch.cuda.manual_seed(seed)  # Menetapkan seed pada GPU aktif saat ini
            torch.cuda.manual_seed_all(seed)  # Menetapkan seed pada seluruh GPU yang tersedia
    except ImportError:  # Mengabaikan error secara halus jika PyTorch tidak terpasang
        pass  # Tidak melakukan apa-apa bila modul torch tidak ada
    return seed  # Mengembalikan nilai seed yang diterapkan
```
