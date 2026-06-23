# TakeMeter Planning Document

## Project Overview

For this project, I am building TakeMeter, a text classifier that evaluates discourse quality in an online community. I chose the Reddit community r/csMajors because it is a public, text-heavy community where computer science students discuss internships, recruiting, classes, projects, burnout, rejection, and career uncertainty.

This community is a good fit for a classification task because the discourse is varied. Some posts give useful advice, some describe personal experiences, some make broad claims about the CS job market, and others are mainly emotional reactions. These distinctions matter because people in the community often look for useful guidance, but the subreddit also contains anxiety-driven posts and unsupported claims that can shape how students feel about their career options.

## Community

Chosen community: r/csMajors

I chose r/csMajors because it is active and focused on computer science student experiences. The community has many posts and comments about internships, job applications, interviews, resumes, school, projects, LeetCode, rejections, and recruiting. This creates enough variation for a discourse-quality classifier because not every post is trying to do the same thing.

A useful classifier for this community should not only decide whether a post is “good” or “bad.” Instead, it should identify what kind of discourse the post represents: advice, experience, unsupported opinion, or emotional reaction.

## Labels

I will use four mutually exclusive labels:

### 1. actionable_advice

Definition: A post or comment is labeled `actionable_advice` if it gives specific advice, steps, resources, or recommendations that another CS student could realistically act on.

Clear example 1:
“Apply to smaller local companies too, not just FAANG. I got more responses after changing my search to include local IT internships and university research labs.”

Clear example 2:
“Before your technical interview, review arrays, hash maps, two pointers, and basic graph traversal. Then do mock interviews instead of only solving problems alone.”

Possible uncertain example:
“Just keep applying and fix your resume.”

Decision:
This is only `actionable_advice` if the post includes enough specific detail to act on. If it is vague motivation without concrete steps, I will label it as `emotional_reaction` or `unsupported_take`, depending on the wording.

### 2. personal_experience

Definition: A post or comment is labeled `personal_experience` if it mainly shares the writer’s own experience with classes, internships, recruiting, interviews, rejection, burnout, or school.

Clear example 1:
“I applied to around 120 internships last semester and only got two interviews. After adding my class project and research experience to my resume, I started getting more callbacks.”

Clear example 2:
“I failed my first technical interview because I froze on a simple array problem. After that, I practiced explaining my thought process out loud.”

Possible uncertain example:
“I got rejected from every internship, so the market is impossible.”

Decision:
If the post mostly describes what happened to the writer, I will label it `personal_experience`. If the personal story is mainly used to make a broad unsupported claim, I will label it `unsupported_take`.

### 3. unsupported_take

Definition: A post or comment is labeled `unsupported_take` if it makes a broad claim or strong opinion about CS, internships, recruiting, companies, school, or the job market without enough evidence or explanation.

Clear example 1:
“CS is completely dead now. Nobody should major in it anymore.”

Clear example 2:
“If you do not go to a top school, you have basically no chance of getting an internship.”

Possible uncertain example:
“The market is bad because I applied to 200 jobs and got no interviews.”

Decision:
This is difficult because it includes personal experience, but the final claim generalizes from one person’s situation to the whole market. If the main purpose is to make a broad conclusion without strong evidence, I will label it `unsupported_take`.

### 4. emotional_reaction

Definition: A post or comment is labeled `emotional_reaction` if it mainly expresses stress, frustration, excitement, fear, doom, relief, or another emotion without giving much advice or argument.

Clear example 1:
“I am so tired of applying. I feel like I’m doing everything wrong.”

Clear example 2:
“I finally got an internship offer. I actually cannot believe it.”

Possible uncertain example:
“I got rejected again and I think I’m not good enough for CS.”

Decision:
If the focus is mainly the person’s feeling in the moment, I will label it `emotional_reaction`. If the post includes a detailed story about what happened, I will label it `personal_experience`.

## Label Decision Rules

When a post feels like it could fit multiple labels, I will use this priority order:

1. If it gives clear steps, advice, resources, or recommendations, label it `actionable_advice`.
2. Else if it mainly tells what happened to the writer, label it `personal_experience`.
3. Else if it makes a broad claim or strong opinion without enough evidence, label it `unsupported_take`.
4. Else if it mainly expresses emotion, label it `emotional_reaction`.

This priority order should help keep the labels mutually exclusive.

## Hard Edge Cases

The hardest anticipated edge case is a post that combines personal experience with a broad claim about the CS job market.

Example:
“I applied to 300 internships and got zero offers. CS is cooked and nobody can get hired anymore.”

Possible labels:
- `personal_experience`, because the writer describes their own recruiting result.
- `unsupported_take`, because the writer makes a broad claim about the entire CS market.
- `emotional_reaction`, because the tone is frustrated and discouraged.

Decision:
I would label this as `unsupported_take` because the post uses one personal experience to make a broad claim about the entire field. If the same post focused on the writer’s process, timeline, resume changes, or interview experience, I would label it `personal_experience`. If it mainly expressed sadness or panic without a broad claim, I would label it `emotional_reaction`.

Another difficult case is advice that is too vague.

Example:
“Just grind LeetCode and network.”

Possible labels:
- `actionable_advice`, because it tells people what to do.
- `unsupported_take`, because it is a broad claim without explanation.

Decision:
I would label this as `unsupported_take` unless the post gives more specific steps, such as what topics to study, how often to practice, or how to network.

## Data Collection Plan

I will collect at least 200 public posts or comments from r/csMajors. I will use only public content and will not collect private messages, private servers, or anything behind authentication.

I will save the dataset as a single CSV file named `takemeter_dataset.csv` with at least these columns:

- `text`: the post or comment text
- `label`: one of the four label strings
- `notes`: optional notes for difficult or borderline examples

Target label distribution:

- `actionable_advice`: about 50 examples
- `personal_experience`: about 50 examples
- `unsupported_take`: about 50 examples
- `emotional_reaction`: about 50 examples

I will aim for balance, but exact equality is not required. If one label has more than 70% of the dataset, I will collect more examples from the underrepresented labels before training. If one label is underrepresented, I will search for posts and comments that are more likely to contain that discourse type, such as advice threads for `actionable_advice` or rejection/burnout threads for `emotional_reaction`.

The starter notebook will handle the train, validation, and test split automatically, so I will keep the dataset as one complete labeled CSV file.

## Evaluation Metrics

I will evaluate both the zero-shot Groq baseline and the fine-tuned DistilBERT model on the same test set.

The metrics I will use are:

- Overall accuracy: to measure the total percentage of correct predictions.
- Per-class precision: to check whether predictions for each label are reliable.
- Per-class recall: to check whether the model misses many real examples of a label.
- Per-class F1 score: to balance precision and recall for each label.
- Confusion matrix: to see which labels are being confused with each other.

Accuracy alone is not enough because the dataset may not be perfectly balanced. A model could perform well overall while doing poorly on one label, especially if that label has fewer examples. Per-class metrics are important because each label represents a different kind of discourse in the community.

## Definition of Success

A useful classifier should perform better than the zero-shot Groq baseline and should not completely fail on any individual label.

My target success criteria are:

- Fine-tuned model overall accuracy of at least 70%.
- Fine-tuned model improves over the zero-shot baseline by at least 5 percentage points.
- Each label has an F1 score of at least 0.60.
- The confusion matrix should not show one label being ignored entirely.

For a real community tool, I would consider the model “good enough” only if it consistently separates actionable advice from unsupported takes and emotional reactions. The most important practical goal is helping identify posts that are actually useful to students.

## AI Tool Plan

### Label stress-testing

I will use an AI tool to stress-test my label definitions before labeling the full dataset. I will give the AI my four label definitions and ask it to generate 5–10 borderline r/csMajors-style posts. If I cannot classify those examples cleanly, I will revise the label definitions or decision rules before labeling 200 examples.

### Annotation assistance

I may use an LLM to pre-label some examples, but I will manually review every label before adding it to the final dataset. If I use pre-labeling, I will disclose it in the README and track it in the `notes` column. I will not treat AI labels as final without human review.

### Failure analysis

After training, I will give an AI tool a list of wrong predictions and ask it to identify possible patterns, such as short posts, sarcasm, vague advice, or confusion between personal experience and unsupported takes. I will then verify those patterns myself by rereading the examples before including them in the README.

## Stretch Features

I am not planning to start a stretch feature yet. If I decide to do one later, I will update this planning document before starting it.