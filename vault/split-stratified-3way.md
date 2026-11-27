---
id: split-stratified-3way
title: Stratified Train / Val / Test Split
type: helper
category: modeling
stack: [python, pandas, scikit-learn]
tags: [split, stratify, train-test, leakage-free]
assumptions:
  - Target kolom bertipe diskret/kategorikal dengan minimal 2 sampel per kelas.
  - Lakukan split sebelum fitting scaler, imputer, atau encoder.
---

```python
import pandas as pd
from sklearn.model_selection import train_test_split


def split_stratified_3way(
    df: pd.DataFrame,
    target_col: str,
    test_size: float = 0.2,
    val_size: float = 0.2,
    random_state: int = 42,
):
    train_val, test = train_test_split(
        df,
        test_size=test_size,
        stratify=df[target_col],
        random_state=random_state,
    )
    rel_val = val_size / (1.0 - test_size)
    train, val = train_test_split(
        train_val,
        test_size=rel_val,
        stratify=train_val[target_col],
        random_state=random_state,
    )
    return train, val, test
```
