---
id: clean-snake-case-columns
title: Normalize DataFrame Column Names to snake_case
type: helper
category: cleaning
stack: [python, pandas]
tags: [columns, snake-case, preprocessing, cleaning]
assumptions:
  - Nama kolom bertipe string atau dapat dikonversi ke string.
notes: Menghindari spasi, huruf kapital campuran, dan karakter non-alfanumerik pada nama kolom.
---

```python
import re
import pandas as pd


def to_snake_case_columns(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    cleaned = []
    for col in out.columns:
        name = re.sub(r"[^0-9a-zA-Z]+", "_", str(col).strip())
        name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
        name = re.sub(r"_+", "_", name).strip("_").lower()
        cleaned.append(name or "col")
    out.columns = cleaned
    return out
```
