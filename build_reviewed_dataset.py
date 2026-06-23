import pandas as pd
from pathlib import Path
from collections import Counter

RAW_PATH = Path("raw_reddit_examples.csv")
BACKUP_PATH = Path("takemeter_dataset_before_review_rebuild.csv")
OUT_PATH = Path("takemeter_dataset.csv")

LABELS = [
    "actionable_advice",
    "personal_experience",
    "help_request",
    "opinion_or_reaction",
]

def clean_text(text):
    text = str(text).replace("\n", " ").replace("\r", " ")
    return " ".join(text.split()).strip()

def should_skip(text):
    t = text.lower()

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

    words = text.split()

    if len(words) < 8:
        return True

    if len(words) > 220:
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
    ]

    advice_patterns = [
        "you should", "you need to", "you have to", "do not", "don't",
        "avoid", "make sure", "focus on", "start with", "practice",
        "apply to", "rewrite", "include", "prepare", "study",
        "learn", "build", "network", "cold email", "here's how",
        "here is how", "my advice", "tip:", "tldr", "save your money",
        "use the star format", "write down", "review", "stop wasting",
    ]

    personal_patterns = [
        "i applied", "i got", "i had", "i was", "i am", "i'm",
        "i recently", "i graduated", "i failed", "i bombed",
        "i accepted", "i rejected", "i have been", "i’ve been",
        "my interview", "my internship", "my resume", "my offer",
        "my manager", "my recruiter", "after i", "during my",
        "last semester", "this semester",
    ]

    reaction_patterns = [
        "i hate", "i wish", "i feel", "losing all hope", "scared",
        "annoyed", "tired", "cooked", "doomed", "terrible",
        "impossible", "dead", "over", "rant", "frustrated",
        "depressed", "hopeless", "burned out", "burnt out",
        "tech is", "cs is", "the market is", "industry is",
        "this field", "vibe coding", "doesn't make sense",
        "why senior devs", "new grads really bad",
    ]

    # Priority:
    # 1. clear advice
    # 2. help request
    # 3. personal experience
    # 4. opinion/reaction

    # But questions asking for advice/info should be help_request first.
    if has_q and any(p in t for p in help_patterns):
        return "help_request", "reviewed-rule: asks community for advice/info"

    if any(p in t for p in help_patterns):
        return "help_request", "reviewed-rule: asks community for advice/info/feedback"

    if any(p in t for p in advice_patterns):
        return "actionable_advice", "reviewed-rule: gives concrete recommendation/action"

    if any(p in t for p in reaction_patterns):
        return "opinion_or_reaction", "reviewed-rule: broad opinion or emotional reaction"

    if any(p in t for p in personal_patterns):
        return "personal_experience", "reviewed-rule: first-person experience"

    if has_q:
        return "help_request", "reviewed-rule: question format"

    return "opinion_or_reaction", "reviewed-rule: defaulted to opinion/reaction"

raw = pd.read_csv(RAW_PATH)
raw["text"] = raw["text"].apply(clean_text)
raw = raw.drop_duplicates(subset=["text"]).copy()
raw = raw[~raw["text"].apply(should_skip)].copy()

labels_notes = raw["text"].apply(classify)
raw["label"] = labels_notes.apply(lambda x: x[0])
raw["notes"] = labels_notes.apply(lambda x: x[1])

# Backup current dataset before overwriting.
if OUT_PATH.exists():
    old = pd.read_csv(OUT_PATH)
    old.to_csv(BACKUP_PATH, index=False)

# Balance the dataset so one class does not dominate.
selected_parts = []
target_each = 50

for label in LABELS:
    bucket = raw[raw["label"] == label].head(target_each)
    selected_parts.append(bucket)

selected = pd.concat(selected_parts, ignore_index=True)

# If not enough examples, fill up to 200 while keeping no label over 70.
if len(selected) < 200:
    selected_texts = set(selected["text"].str.lower())
    counts = Counter(selected["label"])

    remaining = raw[~raw["text"].str.lower().isin(selected_texts)].copy()

    extra_rows = []

    for _, row in remaining.iterrows():
        if len(selected) + len(extra_rows) >= 200:
            break

        label = row["label"]

        if counts[label] >= 70:
            continue

        extra_rows.append(row)
        counts[label] += 1

    if extra_rows:
        selected = pd.concat([selected, pd.DataFrame(extra_rows)], ignore_index=True)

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
print()
print("Backup saved to:", BACKUP_PATH if BACKUP_PATH.exists() else "no previous dataset found")
