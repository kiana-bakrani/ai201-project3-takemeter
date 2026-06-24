# Model Comparison

## Accuracy

| Model | Accuracy |
|---|---:|
| Zero-shot baseline (Groq) | 0.6333 |
| Fine-tuned DistilBERT | 0.6667 |

## Improvement

Fine-tuning improvement: +0.0333

## Interpretation

The fine-tuned DistilBERT model outperformed the zero-shot Groq baseline by 3.33 percentage points on the same held-out test set. The improvement is smaller than the target success criterion of 5 percentage points, but it still shows that task-specific fine-tuning helped slightly compared to the zero-shot prompt.
