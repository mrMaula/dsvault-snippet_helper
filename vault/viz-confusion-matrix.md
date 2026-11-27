---
id: viz-confusion-matrix
title: Confusion Matrix Plot with Matplotlib
type: snippet
category: viz
stack: [python, scikit-learn, matplotlib]
tags: [confusion-matrix, plot, evaluation, matplotlib]
assumptions:
  - y_true dan y_pred sudah selaras indeks/urutannya.
---

```python
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

cm = confusion_matrix(y_true, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
fig, ax = plt.subplots(figsize=(5, 4))
disp.plot(ax=ax, cmap="Blues", colorbar=False)
ax.set_title("Confusion Matrix")
plt.tight_layout()
plt.show()
```
