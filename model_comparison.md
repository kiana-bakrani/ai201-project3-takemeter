# Model Comparison

## Accuracy

| Model | Accuracy |
|---|---:|
| Zero-shot baseline (Groq) | 0.633 |
| Fine-tuned DistilBERT | 0.667 |

## Improvement

Fine-tuning improvement: +0.033

## Interpretation

The fine-tuned DistilBERT model outperformed the zero-shot Groq baseline by 3.3 percentage points on the same held-out test set. The improvement was smaller than the original success target of 5 percentage points, but the fine-tuned model still performed slightly better overall.

The fine-tuned model was strongest on help_request recall and advice_or_explanation precision. Its biggest weakness was opinion_or_reaction recall, because it often mislabeled emotional or reflective posts as help_request.
