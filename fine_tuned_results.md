# Fine-Tuned Model Results

Model: distilbert-base-uncased  
Training setup: fine-tuned on 140 training examples, validated on 30 examples, tested on 30 examples  
Test set size: 30  

## Overall Accuracy

Fine-tuned model accuracy: 0.667

## Per-Class Metrics

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| help_request | 0.55 | 1.00 | 0.71 | 11 |
| advice_or_explanation | 1.00 | 0.67 | 0.80 | 9 |
| opinion_or_reaction | 0.75 | 0.30 | 0.43 | 10 |

## Confusion Matrix

Rows are true labels. Columns are predicted labels.

| True \ Predicted | help_request | advice_or_explanation | opinion_or_reaction |
|---|---:|---:|---:|
| help_request | 11 | 0 | 0 |
| advice_or_explanation | 2 | 6 | 1 |
| opinion_or_reaction | 7 | 0 | 3 |

## Wrong Predictions

Wrong predictions: 10 / 30

### Wrong Prediction 1

Text: At an internship I’ve been loving, but got an Amazon Interview  
True label: opinion_or_reaction  
Predicted label: help_request  
Confidence: 0.37  

Analysis: This example is short and reads like a situation someone might ask advice about. The model likely learned that internship/interview scenario titles often correspond to help requests.

### Wrong Prediction 2

Text: I am attending a career fair with my top companies (amazon, microsoft, capital one) I just want to make sure im prepared <image>  
True label: advice_or_explanation  
Predicted label: help_request  
Confidence: 0.34  

Analysis: This is probably a labeling edge case. The text sounds more like a request for preparation advice than advice being given to others. This suggests some dataset labels may still be noisy.

### Wrong Prediction 3

Text: Waves of graduates flowing into an already saturated job market.  
True label: opinion_or_reaction  
Predicted label: help_request  
Confidence: 0.36  

Analysis: The text is a broad reaction about the job market, but it is short and lacks strong emotional wording. The model may have defaulted to help_request because many short r/csMajors titles in the dataset are questions or advice-seeking posts.

### Wrong Prediction 4

Text: I'm losing all hope in the job search - need motivation  
True label: opinion_or_reaction  
Predicted label: help_request  
Confidence: 0.37  

Analysis: The phrase “need motivation” may look like a request, but the main content is emotional discouragement. This shows the boundary between help_request and opinion_or_reaction is difficult when an emotional post also asks for reassurance.

## Failure Pattern

The biggest error pattern is over-predicting help_request. The model correctly identified all true help_request examples, but it also predicted help_request for many opinion_or_reaction examples. This means the model learned the help-seeking style of r/csMajors strongly, but it struggled to distinguish emotional or reflective posts from posts asking for advice.
