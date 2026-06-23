# TakeMeter Planning Document

## Project Overview

For this project, I am building TakeMeter, a text classifier that evaluates discourse quality in an online community. I chose the Reddit community r/csMajors because it is a public, text-heavy community where computer science students discuss internships, recruiting, classes, projects, burnout, rejection, resumes, interviews, and career uncertainty.

This community is a good fit for a classification task because the discourse is varied. Many posts ask for advice, some posts give explanations or recommendations, and others mainly share opinions, reactions, anxiety, or personal experiences. These distinctions matter because people in r/csMajors often use the community to decide what to do next in school, recruiting, or interview preparation.

## Community

Chosen community: r/csMajors

I chose r/csMajors because it is active and focused on computer science student experiences. The community has many public posts and comments about internships, job applications, interviews, resumes, school, projects, LeetCode, rejections, recruiting timelines, and career anxiety.

A useful classifier for this community should not only decide whether a post is “good” or “bad.” Instead, it should identify the role a post plays in the discussion: asking for help, giving advice or explanation, or expressing an opinion/reaction.

## Final Label Taxonomy

After collecting and reading real r/csMajors examples, I revised my original four-label taxonomy into a cleaner three-label taxonomy. The real data had many posts asking for help, so the final labels are designed around the most common discourse patterns in the community.

I will use three mutually exclusive labels:

## 1. help_request

Definition: A post is labeled `help_request` if it asks the community for advice, feedback, reassurance, clarification, or information.

Clear example 1:
“Third-year student, know Python, built and deployed SaaS projects, want an internship in the next 2 months. What should I focus on?”

Clear example 2:
“When do new grad SWE interviews actually start for the fall 2026 cycle?”

Difficult example:
“Here’s how I’m currently thinking about my future. What perspective might I be missing?”

Decision:
Even though the post includes personal background, the main purpose is asking the community for feedback, so I label it `help_request`.

## 2. advice_or_explanation

Definition: A post is labeled `advice_or_explanation` if it gives advice, explanation, warnings, steps, recommendations, or useful information to others.

Clear example 1:
“You need more content related to the skills listed in the job descriptions, and your resume should put projects or experience before less important sections.”

Clear example 2:
“If you are still getting wrecked in interviews after months of prep, the issue might not be what you are studying. Practice explaining your reasoning out loud and reviewing mistakes.”

Difficult example:
“I feel like your resume has too much going on and I do not know where to start.”

Decision:
This is borderline because it is subjective, but it is still feedback directed at another person. I label it `advice_or_explanation` if the post gives useful explanation or critique to someone else.

## 3. opinion_or_reaction

Definition: A post is labeled `opinion_or_reaction` if it mainly expresses a personal experience, emotion, rant, broad opinion, anxiety, frustration, excitement, or reflection.

Clear example 1:
“I’m losing all hope in the job search and need motivation.”

Clear example 2:
“Vibe coding as a CS major doesn’t make sense.”

Difficult example:
“CS junior with no resume, no standout projects, nothing. 3.5 GPA.”

Decision:
This does not clearly ask for advice and does not give advice to others. It mainly expresses the writer’s situation and anxiety, so I label it `opinion_or_reaction`.

## Label Decision Rules

I will use this priority order:

1. If the post is mainly asking a question or requesting advice/info, label it `help_request`.
2. Else if the post gives concrete advice, warnings, explanations, or recommendations, label it `advice_or_explanation`.
3. Else label it `opinion_or_reaction`.

## Hard Edge Cases

The hardest edge case is a post that gives background and then asks a question.

Example:
“I am a junior with Python projects and no internship. I want an internship in the next two months. What should I focus on?”

Possible labels:
- `opinion_or_reaction`, because the writer shares their personal situation.
- `help_request`, because the main purpose is asking what to do.

Decision:
I label this as `help_request` because the main purpose is to ask the community for advice.

Another difficult case is feedback that sounds like an opinion.

Example:
“I feel like your resume has too much going on. I do not know where to start.”

Possible labels:
- `opinion_or_reaction`, because the writer says “I feel.”
- `advice_or_explanation`, because it gives feedback to another person.

Decision:
I label this as `advice_or_explanation` when the comment is directed at helping another user understand or improve something.

A third difficult case is a post that shares a personal story without directly asking for help.

Example:
“I’m losing all hope in the job search and need motivation.”

Possible labels:
- `help_request`, because the writer says they need motivation.
- `opinion_or_reaction`, because the main content is emotional reaction.

Decision:
I label this as `opinion_or_reaction` because the post mainly expresses discouragement rather than asking a specific question.

## Data Collection Plan

I collected public posts and comments from r/csMajors using old Reddit HTML pages. I did not collect usernames, private messages, or content behind authentication.

The final dataset is saved as:

`takemeter_dataset.csv`

The CSV has three columns:

- `text`: the post or comment text
- `label`: one of the three final label strings
- `notes`: notes about the labeling rule used

The final dataset has 200 labeled examples:

- `help_request`: 70 examples
- `opinion_or_reaction`: 70 examples
- `advice_or_explanation`: 60 examples

This distribution is balanced enough for training because no label accounts for more than 70% of the dataset.

## Evaluation Metrics

I will evaluate both the zero-shot Groq baseline and the fine-tuned DistilBERT model on the same test set.

The metrics I will use are:

- Overall accuracy: to measure the total percentage of correct predictions.
- Per-class precision: to check whether predictions for each label are reliable.
- Per-class recall: to check whether the model misses many real examples of a label.
- Per-class F1 score: to balance precision and recall for each label.
- Confusion matrix: to see which labels are being confused with each other.

Accuracy alone is not enough because a model could do well overall while performing poorly on one label. Per-class metrics are important because each label represents a different discourse role in the community.

## Definition of Success

A useful classifier should perform better than the zero-shot Groq baseline and should not completely fail on any individual label.

My target success criteria are:

- Fine-tuned model overall accuracy of at least 70%.
- Fine-tuned model improves over the zero-shot Groq baseline by at least 5 percentage points.
- Each label has an F1 score of at least 0.60.
- The confusion matrix should not show one label being ignored entirely.

For a real community tool, I would consider the model useful if it can reliably separate posts asking for help from posts giving advice or explanation. That distinction matters because a community tool could use it to route unanswered questions, surface helpful explanations, or analyze what kind of discussion dominates the subreddit.

## AI Tool Plan

### Label stress-testing

I used AI assistance to stress-test the label definitions by generating borderline examples and checking whether the labels could handle them. When real r/csMajors data showed that many posts were help-seeking questions, I revised the taxonomy from four labels to three labels.

### Annotation assistance

I used scripts to pre-label examples using rule-based patterns. I then spot-checked the outputs, found errors, revised the labels, and rebuilt the dataset with cleaner rules. The final README will disclose that labeling assistance was used and manually reviewed.

### Failure analysis

After training, I will give the wrong predictions to an AI tool and ask it to identify possible patterns, such as questions being confused with emotional reactions or advice being confused with opinion. I will verify those patterns myself before writing them in the README.

## Stretch Features

I am not planning to start a stretch feature yet. If I decide to do one later, I will update this planning document before starting it.
