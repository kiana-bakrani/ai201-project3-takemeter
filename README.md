# TakeMeter: r/csMajors Discourse Classifier

TakeMeter is a fine-tuned text classifier that evaluates the discourse role of posts and comments from the Reddit community `r/csMajors`.

The goal is not to decide whether a post is simply “good” or “bad.” Instead, the classifier identifies what role the post plays in the community discussion: asking for help, giving advice or explanation, or expressing an opinion or reaction.

## Community Choice

I chose `r/csMajors`, a public Reddit community where computer science students discuss internships, recruiting, interviews, resumes, projects, school, LeetCode, rejection, burnout, and career uncertainty.

This community is a good fit for a classification task because the discourse is varied. Some posts are direct help requests, some comments give concrete advice, and others are mainly emotional reactions or broad opinions about the CS job market. These distinctions matter because students often use the community to decide what to do next in school, recruiting, or interview preparation.

## Label Taxonomy

After reviewing real `r/csMajors` examples, I used a three-label taxonomy.

### 1. `help_request`

Definition: The post asks the community for advice, feedback, reassurance, clarification, or information.

Examples:

| Example                                                                                                                               | Why it fits                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| “Third-year student, know Python, built and deployed SaaS projects, want an internship in the next 2 months. What should I focus on?” | The writer gives background but mainly asks what to do next. |
| “When do new grad SWE interviews actually start for fall 2026 cycle?”                                                                 | The post asks for information from the community.            |

### 2. `advice_or_explanation`

Definition: The post gives advice, explanation, warnings, steps, recommendations, or useful information to others.

Examples:

| Example                                                                                                                                                           | Why it fits                                      |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| “You need more content related to wanted skills, and your resume should move projects or experience before less important sections.”                              | The post gives specific resume feedback.         |
| “If you are still getting wrecked in interviews after months of prep, the issue might not be what you are studying. Practice explaining your reasoning out loud.” | The post gives a recommendation and explanation. |

### 3. `opinion_or_reaction`

Definition: The post mainly expresses a personal experience, emotion, rant, broad opinion, anxiety, frustration, excitement, or reflection.

Examples:

| Example                                                      | Why it fits                                   |
| ------------------------------------------------------------ | --------------------------------------------- |
| “I’m losing all hope in the job search and need motivation.” | The main content is emotional discouragement. |
| “Vibe coding as a CS major doesn’t make sense.”              | The post expresses an opinion or reaction.    |

## Label Decision Rules

I used this priority order:

1. If the post is mainly asking a question or requesting advice or information, label it `help_request`.
2. Else if the post gives concrete advice, warnings, explanations, or recommendations, label it `advice_or_explanation`.
3. Else label it `opinion_or_reaction`.

## Difficult-to-Label Examples

### Difficult Example 1

Text: “Here’s how I’m currently thinking about my future. What perspective might I be missing?”

Possible labels:

* `opinion_or_reaction`
* `help_request`

Decision: `help_request`

Reason: Even though it includes personal reflection, the main purpose is asking the community for feedback.

### Difficult Example 2

Text: “I feel like your resume has too much going on and I do not know where to start.”

Possible labels:

* `opinion_or_reaction`
* `advice_or_explanation`

Decision: `advice_or_explanation`

Reason: The wording sounds subjective, but it is still feedback directed toward helping another user improve their resume.

### Difficult Example 3

Text: “I’m losing all hope in the job search and need motivation.”

Possible labels:

* `help_request`
* `opinion_or_reaction`

Decision: `opinion_or_reaction`

Reason: The phrase “need motivation” sounds like a request, but the main content is emotional reaction and discouragement.

## Dataset

I collected public posts and comments from `r/csMajors` using old Reddit HTML pages. I did not collect usernames, private messages, or content behind authentication.

Dataset file:

```text
takemeter_dataset.csv
```

Columns:

| Column  | Description                          |
| ------- | ------------------------------------ |
| `text`  | The post or comment text             |
| `label` | One of the three final label strings |
| `notes` | Notes about the labeling rule used   |

Final label distribution:

| Label                   |   Count | Percentage |
| ----------------------- | ------: | ---------: |
| `help_request`          |      70 |      35.0% |
| `opinion_or_reaction`   |      70 |      35.0% |
| `advice_or_explanation` |      60 |      30.0% |
| **Total**               | **200** | **100.0%** |

The dataset is balanced enough for this project because no label dominates the dataset.

## Data Collection and Labeling Process

I first planned a four-label taxonomy, but after collecting real `r/csMajors` examples, I found that many posts were help-seeking questions. I revised the taxonomy into three cleaner labels: `help_request`, `advice_or_explanation`, and `opinion_or_reaction`.

I used scripts to collect public examples and apply rule-based pre-labels. I then spot-checked the labels, found incorrect label patterns, revised the taxonomy, and rebuilt the dataset. The final dataset contains 200 labeled examples.

## Fine-Tuning Approach

Base model:

```text
distilbert-base-uncased
```

Training setup:

| Setting          | Value        |
| ---------------- | ------------ |
| Train split      | 140 examples |
| Validation split | 30 examples  |
| Test split       | 30 examples  |
| Epochs           | 3            |
| Learning rate    | 2e-5         |
| Batch size       | 16           |

I kept the default hyperparameters from the starter notebook because this dataset is small, and the goal was to compare a simple fine-tuning run against a zero-shot baseline rather than tune aggressively.

## Baseline

The baseline model was Groq `llama-3.3-70b-versatile` used as a zero-shot classifier on the same test set.

Baseline prompt summary:

```text
Classify this r/csMajors Reddit post/comment into exactly one label:
help_request, advice_or_explanation, or opinion_or_reaction.

Use the label definitions and decision rules.
Output only the label name.
```

The baseline produced 30 parseable responses out of 30 test examples.

## Evaluation Results

Both models were evaluated on the same held-out test set of 30 examples.

### Overall Accuracy

| Model                    | Accuracy |
| ------------------------ | -------: |
| Zero-shot baseline, Groq |    0.633 |
| Fine-tuned DistilBERT    |    0.667 |

Fine-tuning improvement:

```text
+0.033
```

The fine-tuned model improved over the baseline by 3.3 percentage points. This is an improvement, but it did not reach my original success target of a 5 percentage point improvement.

## Baseline Per-Class Metrics

| Label                   | Precision | Recall |       F1 | Support |
| ----------------------- | --------: | -----: | -------: | ------: |
| `help_request`          |      0.61 |   1.00 |     0.76 |      11 |
| `advice_or_explanation` |      0.75 |   0.33 |     0.46 |       9 |
| `opinion_or_reaction`   |      0.62 |   0.50 |     0.56 |      10 |
| **Accuracy**            |           |        | **0.63** |      30 |
| **Macro avg**           |      0.66 |   0.61 |     0.59 |      30 |
| **Weighted avg**        |      0.66 |   0.63 |     0.60 |      30 |

## Fine-Tuned Model Per-Class Metrics

| Label                   | Precision | Recall |       F1 | Support |
| ----------------------- | --------: | -----: | -------: | ------: |
| `help_request`          |      0.55 |   1.00 |     0.71 |      11 |
| `advice_or_explanation` |      1.00 |   0.67 |     0.80 |       9 |
| `opinion_or_reaction`   |      0.75 |   0.30 |     0.43 |      10 |
| **Accuracy**            |           |        | **0.67** |      30 |
| **Macro avg**           |      0.77 |   0.66 |     0.65 |      30 |
| **Weighted avg**        |      0.75 |   0.67 |     0.64 |      30 |

## Fine-Tuned Confusion Matrix

Rows are true labels. Columns are predicted labels.

| True \ Predicted        | `help_request` | `advice_or_explanation` | `opinion_or_reaction` |
| ----------------------- | -------------: | ----------------------: | --------------------: |
| `help_request`          |             11 |                       0 |                     0 |
| `advice_or_explanation` |              2 |                       6 |                     1 |
| `opinion_or_reaction`   |              7 |                       0 |                     3 |

The model correctly classified all true `help_request` examples, but it also over-predicted `help_request`. The largest failure pattern was true `opinion_or_reaction` examples being predicted as `help_request`.

The saved image version of the confusion matrix is included in the repo as:

```text
confusion_matrix.png
```

## Wrong Prediction Analysis

The fine-tuned model made 10 wrong predictions out of 30 test examples.

### Wrong Prediction 1

Text: “At an internship I’ve been loving, but got an Amazon Interview”

True label: `opinion_or_reaction`
Predicted label: `help_request`
Confidence: 0.37

Analysis: This example is short and sounds like a situation where the writer might be asking what to do. The model likely learned that internship and interview scenario titles often correspond to help requests.

### Wrong Prediction 2

Text: “I am attending a career fair with my top companies (amazon, microsoft, capital one) I just want to make sure im prepared <image>”

True label: `advice_or_explanation`
Predicted label: `help_request`
Confidence: 0.34

Analysis: This is probably a labeling edge case. The wording sounds more like a request for preparation advice than advice being given to others. This suggests some labels in the dataset may still be noisy.

### Wrong Prediction 3

Text: “Waves of graduates flowing into an already saturated job market.”

True label: `opinion_or_reaction`
Predicted label: `help_request`
Confidence: 0.36

Analysis: The text is a broad reaction about the job market, but it is short and lacks strong emotional wording. The model may have defaulted to `help_request` because many short `r/csMajors` titles in the dataset are questions or advice-seeking posts.

### Wrong Prediction 4

Text: “I’m losing all hope in the job search - need motivation”

True label: `opinion_or_reaction`
Predicted label: `help_request`
Confidence: 0.37

Analysis: The phrase “need motivation” may look like a request, but the main content is emotional discouragement. This shows the boundary between `help_request` and `opinion_or_reaction` is difficult when an emotional post also asks for reassurance.

## Error Pattern Analysis

The biggest error pattern is over-predicting `help_request`.

The fine-tuned model achieved 1.00 recall on `help_request`, meaning it caught every true help request in the test set. However, it also predicted `help_request` for many posts that were actually `opinion_or_reaction`.

This suggests that the model learned a broad “student seeking help” signal, but it did not always distinguish between:

* a direct request for advice or information
* an emotional post that indirectly asks for reassurance
* a short title describing a stressful situation

To improve this, I would collect more `opinion_or_reaction` examples that contain phrases like “need motivation,” “not sure,” or internship/interview scenarios, so the model learns that not every anxious recruiting post is a help request.

## Sample Classifications

| Text                                                                                                                                                        | True Label              | Predicted Label         | Confidence | Result  |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | ----------------------- | ---------: | ------- |
| “I have been applying to the smallest possible software development roles I see because I figure not as many people are interested in lower paying jobs...” | `advice_or_explanation` | `advice_or_explanation` |       0.36 | Correct |
| “Is it too late to apply for Fall AI/SWE Internships 2026?”                                                                                                 | `help_request`          | `help_request`          |       0.38 | Correct |
| “I would go for impact. To be honest most resumes should be getting past the ATS if you have relevant skills...”                                            | `advice_or_explanation` | `advice_or_explanation` |       0.39 | Correct |
| “At an internship I’ve been loving, but got an Amazon Interview”                                                                                            | `opinion_or_reaction`   | `help_request`          |       0.37 | Wrong   |
| “I am attending a career fair with my top companies... I just want to make sure im prepared”                                                                | `advice_or_explanation` | `help_request`          |       0.34 | Wrong   |

One reasonable correct prediction is the resume advice example predicted as `advice_or_explanation`. The post gives direct guidance about focusing resume bullets on impact, so the model’s prediction matches the label definition.

## Reflection: What the Model Learned vs. What I Intended

I intended the model to learn three discourse roles: asking for help, giving advice or explanation, and reacting or sharing an opinion.

The model learned the `help_request` category strongly, but too broadly. It treated many short, anxious, or recruiting-related posts as help requests even when they were labeled as opinions or reactions. This means the learned decision boundary was partly based on surface cues like question-like wording, internship context, and uncertainty, rather than the deeper purpose of the post.

The model performed best on `advice_or_explanation` precision. When it predicted that label, it was usually right. However, it missed some advice or explanation examples, especially short ones or examples that looked like requests.

Overall, the model learned useful signals from the fine-tuning data, but the results show that subjective discourse labels need very careful annotation and more examples around the hardest boundaries.

## Spec Reflection

One way the spec helped was by forcing me to define labels and edge cases before training. That made it easier to recognize when the first taxonomy did not fit the real data.

One way my implementation diverged from the original plan was the label taxonomy. I originally planned four labels, but after collecting real `r/csMajors` posts, I found that the data had many help-seeking questions and fewer cleanly separable categories. I revised the taxonomy to three labels because it better matched the real community discourse.

## AI Usage

I used AI assistance in several parts of the project.

### 1. Label stress-testing

I used AI to generate borderline examples for the initial label definitions. This helped reveal where categories overlapped, especially between personal experience, emotional reaction, and unsupported opinion. I revised the taxonomy after reviewing real examples from the community.

### 2. Annotation assistance

I used scripts and AI-guided reasoning to pre-label collected examples with rule-based patterns. I did not treat the pre-labels as final without review. I spot-checked the output, found labeling problems, and rebuilt the dataset using a cleaner three-label taxonomy.

### 3. Failure analysis

I used AI assistance to organize wrong predictions into failure patterns. I then verified the pattern myself using the confusion matrix and the wrong-prediction list. The main verified pattern was over-prediction of `help_request`.

## Files in This Repository

| File                            | Purpose                                                                                                        |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `planning.md`                   | Planning document with community choice, labels, edge cases, data plan, metrics, success criteria, and AI plan |
| `takemeter_dataset.csv`         | Final 200-example labeled dataset                                                                              |
| `labels.md`                     | Final label definitions and decision rules                                                                     |
| `collect_old_reddit.py`         | Script used to collect public examples from old Reddit HTML                                                    |
| `build_clean_3label_dataset.py` | Script used to build the final three-label dataset                                                             |
| `evaluation_results.json`       | Exported model comparison results                                                                              |
| `confusion_matrix.png`          | Fine-tuned model confusion matrix image                                                                        |
| `baseline_results.md`           | Baseline metrics notes                                                                                         |
| `fine_tuned_results.md`         | Fine-tuned model metrics notes                                                                                 |
| `model_comparison.md`           | Accuracy comparison notes                                                                                      |
