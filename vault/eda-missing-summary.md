---
id: eda-missing-summary
title: Missing Value & Dtype Summary Table
type: helper
category: eda
stack: [python, pandas]
tags: [missing, null, dtype, audit, eda]
assumptions:
  - Input berupa pandas DataFrame yang sudah dimuat ke memori.
notes: Urutkan berdasarkan jumlah missing terbanyak agar kolom bermasalah langsung terlihat.
---

```python
import pandas as pd


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    missing_count = df.isna().sum()
    missing_pct = (missing_count / len(df) * 100).round(2) if len(df) > 0 else 0.0
    summary = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "missing_count": missing_count,
        "missing_pct": missing_pct,
        "nunique": df.nunique(dropna=True),
    })
    return summary.sort_values(by="missing_count", ascending=False)
```
