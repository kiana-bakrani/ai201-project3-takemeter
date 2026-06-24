# Model Comparison

## Accuracy

| Model | Accuracy |
|---|---:|
| Zero-shot baseline (Groq) | 0.633 |
| Fine-tuned DistilBERT | 0.733 |

## Improvement

Fine-tuning improvement: +0.100

## Interpretation

The fine-tuned DistilBERT model outperformed the zero-shot Groq baseline by 10 percentage points on the same held-out test set. This suggests that task-specific fine-tuning helped the model learn the r/csMajors discourse labels better than a general-purpose zero-shot prompt.
