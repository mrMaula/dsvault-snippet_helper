# DS Snippet & Helper Vault

_Read-only_ static single-HTML viewer untuk menyimpan, memvalidasi, mencari, dan menyalin _code snippet_ serta _helper function_ yang sering dipakai di alur kerja _data science_.

## Struktur Folder

```text
.
├── vault/              # Sumber data per item (YAML frontmatter + blok kode)
├── generator/
│   ├── build.py        # Parser, validator, dan generator single HTML
│   └── template.html   # UI dark mode, filter/pencarian, dan syntax highlight
├── dist/
│   └── index.html      # Hasil build lokal (diabaikan oleh .gitignore)
├── .gitignore
├── LICENSE
└── README.md
```

Cara Menjalankan
Jalankan generator dari root repositori:

```Bash
python generator/build.py
```

Buka dist/index.html di browser untuk mencari, memfilter, melihat asumsi data, dan menyalin kode.
Format Item (vault/\*.md)
Setiap file memiliki frontmatter metadata dan satu blok kode berpagar:

```markdown
id: eda-missing-summary
title: Missing Value & Dtype Summary Table
type: helper # snippet | helper
category: eda # cleaning | eda | modeling | evaluation | viz | io
stack: [python, pandas]
tags: [missing, null, eda]
assumptions:

- Input berupa pandas DataFrame di memori.
  notes: Opsional, catatan tambahan atau batasan.
```

```python
import pandas as pd


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.isna().sum().to_frame("missing_count")

Saat `build.py` berjalan, skrip akan memeriksa kelengkapan *field* wajib, keunikan `id`, nilai `type`/`category`, serta validitas sintaks Python (`ast.parse`) sebelum menulis `dist/index.html`.
```
