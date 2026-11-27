---
id: eval-classification-metrics
title: Classification Metrics Summary (Accuracy, Precision, Recall, F1)
type: snippet
category: evaluation
stack: [python, scikit-learn]
tags: [classification, f1, precision, recall, metrics]
assumptions:
  - y_true dan y_pred memiliki panjang sama dan tidak mengandung NaN.
notes: Gunakan average='weighted' atau 'macro' untuk klasifikasi multikelas.
---

```python
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

avg = "binary" if len(set(y_true)) == 2 else "weighted"
metrics = {
    "accuracy": round(accuracy_score(y_true, y_pred), 4),
    "precision": round(precision_score(y_true, y_pred, average=avg, zero_division=0), 4),
    "recall": round(recall_score(y_true, y_pred, average=avg, zero_division=0), 4),
    "f1": round(f1_score(y_true, y_pred, average=avg, zero_division=0), 4),
}
print(metrics)
```
