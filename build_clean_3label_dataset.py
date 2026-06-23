import pandas as pd
from pathlib import Path
from collections import Counter

RAW_PATH = Path("raw_reddit_examples.csv")
OUT_PATH = Path("takemeter_dataset.csv")
BACKUP_PATH = Path("takemeter_dataset_before_3label_rebuild.csv")

LABELS = [
    "help_request",
    "advice_or_explanation",
    "opinion_or_reaction",
]

def clean_text(text):
    text = str(text).replace("\n", " ").replace("\r", " ")
    return " ".join(text.split()).strip()

def should_skip(text):
    t = text.lower()
    words = text.split()

    skip_phrases = [
        "will now be removed under rule",
        "removed under rule",
        "moderator",
        "megathread",
        "weekly thread",
        "application sharing thread",
        "resume roast thread",
        "[removed]",
        "[deleted]",
    ]

    if any(p in t for p in skip_phrases):
        return True

    if len(words) < 8:
        return True

    if len(words) > 240:
        return True

    return False

def classify(text):
    t = text.lower()
    has_q = "?" in text

    help_patterns = [
        "any advice", "advice?", "any tips", "tips?", "what should i",
        "what do i", "what can i", "how do i", "how should i",
        "should i", "can someone", "could someone", "does anyone",
        "has anyone", "has anybody", "anyone know", "anyone have",
        "anyone been", "would appreciate", "need help", "help me",
        "is it fine", "is it okay", "is this normal", "am i cooked",
        "am i screwed", "where do i start", "what are my chances",
        "how to", "when do", "which skill", "which one", "thoughts?",
        "worth it?", "good or bad idea", "feedback", "perspective",
        "what am i missing", "what perspective", "trying to understand",
        "wondering if anyone", "tell me", "recommend", "recommendation",
        "insight", "process?", "loop recently", "heard back",
        "not sure", "don't know if", "do i", "would i",
    ]

    advice_patterns = [
        "you should", "you need to", "you have to", "do not", "don't",
        "avoid", "make sure", "focus on", "start with", "practice",
        "apply to", "rewrite", "include", "prepare", "study",
        "learn", "build", "network", "cold email", "here's how",
        "here is how", "my advice", "tip:", "tldr", "save your money",
        "use the star format", "write down", "review", "stop wasting",
        "i recommend", "i would recommend", "the best way", "try to",
        "you can", "you could", "it helps to",
    ]

    reaction_patterns = [
        "i hate", "i wish", "i feel", "losing all hope", "scared",
        "annoyed", "tired", "cooked", "doomed", "terrible",
        "impossible", "dead", "over", "rant", "frustrated",
        "depressed", "hopeless", "burned out", "burnt out",
        "tech is", "cs is", "the market is", "industry is",
        "this field", "vibe coding", "doesn't make sense",
        "why senior devs", "new grads really bad",
        "i applied", "i got", "i had", "i was", "i'm", "i am",
        "my interview", "my internship", "my resume", "my offer",
    ]

    # Main priority: asking beats everything.
    if has_q:
        return "help_request", "3-label reviewed: question/help request"

    if any(p in t for p in help_patterns):
        return "help_request", "3-label reviewed: asks for advice/info/feedback"

    if any(p in t for p in advice_patterns):
        return "advice_or_explanation", "3-label reviewed: gives advice/explanation/recommendation"

    if any(p in t for p in reaction_patterns):
        return "opinion_or_reaction", "3-label reviewed: personal experience/opinion/reaction"

    return "opinion_or_reaction", "3-label reviewed: default opinion/reaction"

raw = pd.read_csv(RAW_PATH)
raw["text"] = raw["text"].apply(clean_text)
raw = raw.drop_duplicates(subset=["text"]).copy()
raw = raw[~raw["text"].apply(should_skip)].copy()

labels_notes = raw["text"].apply(classify)
raw["label"] = labels_notes.apply(lambda x: x[0])
raw["notes"] = labels_notes.apply(lambda x: x[1])

if OUT_PATH.exists():
    old = pd.read_csv(OUT_PATH)
    old.to_csv(BACKUP_PATH, index=False)

# Try to keep the dataset balanced.
target_counts = {
    "help_request": 70,
    "advice_or_explanation": 60,
    "opinion_or_reaction": 70,
}

selected_parts = []

for label, target in target_counts.items():
    bucket = raw[raw["label"] == label].head(target)
    selected_parts.append(bucket)

selected = pd.concat(selected_parts, ignore_index=True)

# Fill to 200 if any class had fewer than target.
if len(selected) < 200:
    selected_texts = set(selected["text"].str.lower())
    counts = Counter(selected["label"])
    remaining = raw[~raw["text"].str.lower().isin(selected_texts)].copy()

    extra = []

    for _, row in remaining.iterrows():
        if len(selected) + len(extra) >= 200:
            break

        label = row["label"]

        if counts[label] >= 80:
            continue

        extra.append(row)
        counts[label] += 1

    if extra:
        selected = pd.concat([selected, pd.DataFrame(extra)], ignore_index=True)

selected = selected.head(200)
final_df = selected[["text", "label", "notes"]].copy()
final_df.to_csv(OUT_PATH, index=False)

print(f"Saved {len(final_df)} rows to {OUT_PATH}")
print()
print("Label counts:")
print(final_df["label"].value_counts())
print()
print("Label percentages:")
print((final_df["label"].value_counts(normalize=True) * 100).round(2).astype(str) + "%")
print()
print("Columns:", list(final_df.columns))
print("Backup saved to:", BACKUP_PATH)
