---
id: stratified-train-val-test-split
title: Stratified Train / Validation / Test Split
type: helper
category: modeling
stack: [python, scikit-learn, pandas]
tags: [split, imbalance, leakage-free]
assumptions:
  - Target kolom bertipe diskret/kategorikal dengan minimal 2 sampel per kelas.
  - Lakukan split sebelum fitting scaler atau encoder.
---

```python
import pandas as pd
from sklearn.model_selection import train_test_split


def split_stratified_df(
    df: pd.DataFrame,
    target_col: str,
    test_size: float = 0.2,
    val_size: float = 0.2,
    random_state: int = 42,
):
    train_val_df, test_df = train_test_split(
        df,
        test_size=test_size,
        stratify=df[target_col],
        random_state=random_state,
    )
    relative_val = val_size / (1.0 - test_size)
    train_df, val_df = train_test_split(
        train_val_df,
        test_size=relative_val,
        stratify=train_val_df[target_col],
        random_state=random_state,
    )
    return train_df, val_df, test_df
```
