import pandas as pd
from pathlib import Path

RAW_PATH = Path("raw_reddit_examples.csv")
OUT_PATH = Path("takemeter_dataset_autolabeled.csv")

df = pd.read_csv(RAW_PATH)

def clean_text(text):
    text = str(text).replace("\n", " ").replace("\r", " ")
    return " ".join(text.split()).strip()

def suggest_label(text):
    t = text.lower()

    help_patterns = [
        "any advice", "any tips", "what should i", "what do i", "how do i",
        "how should i", "should i", "can someone", "does anyone",
        "has anyone", "anyone know", "anyone have", "would appreciate",
        "need help", "help me", "is it fine", "is it okay",
        "am i cooked", "am i screwed", "where do i start",
        "what are my chances", "how to", "when do", "which one",
        "thoughts?", "advice?", "worth it?", "is this normal",
        "has anybody", "any insight", "recommend", "feedback"
    ]

    advice_patterns = [
        "you should", "you need to", "do not", "don't", "avoid",
        "make sure", "focus on", "start with", "use", "practice",
        "apply to", "rewrite", "include", "prepare", "study",
        "learn", "build", "network", "cold email", "here's how",
        "my advice", "tip:", "tldr", "save your money"
    ]

    personal_patterns = [
        "i applied", "i got", "i had", "i was", "i am", "i'm",
        "my interview", "my internship", "my resume", "my offer",
        "i recently", "i graduated", "i failed", "i bombed",
        "after", "during", "last semester", "this semester",
        "i have been", "i’ve been", "i accepted", "i rejected"
    ]

    reaction_patterns = [
        "i hate", "i wish", "i feel", "i'm losing", "losing all hope",
        "scared", "annoyed", "tired", "cooked", "doomed",
        "terrible", "impossible", "dead", "over", "rant",
        "frustrated", "depressed", "hopeless", "burned out",
        "burnt out", "tech is", "cs is", "the market is",
        "industry is", "this field", "vibe coding", "doesn't make sense"
    ]

    # Priority rule from labels.md:
    # 1. clear advice
    # 2. help request
    # 3. personal experience
    # 4. opinion/reaction

    # Titles that are phrased as questions are usually help requests.
    if "?" in text and any(p in t for p in help_patterns):
        return "help_request", "auto-labeled: asks the community for advice/info"

    # Strong advice language.
    if any(p in t for p in advice_patterns):
        # But if it is mostly asking whether to do something, keep as help_request.
        if "?" in text and any(p in t for p in ["should i", "how do i", "what should i", "any advice", "any tips"]):
            return "help_request", "auto-labeled: question asking for advice"
        return "actionable_advice", "auto-labeled: contains advice/action language"

    # Help request without question mark.
    if any(p in t for p in help_patterns):
        return "help_request", "auto-labeled: asks for advice/info/feedback"

    # Personal experience.
    if any(p in t for p in personal_patterns):
        # If it makes a broad doom claim, classify as opinion/reaction.
        if any(p in t for p in ["cs is dead", "market is cooked", "nobody can", "impossible now", "tech is terrible"]):
            return "opinion_or_reaction", "auto-labeled: personal detail plus broad emotional claim"
        return "personal_experience", "auto-labeled: first-person experience"

    # Opinion/reaction.
    if any(p in t for p in reaction_patterns):
        return "opinion_or_reaction", "auto-labeled: opinion/reaction language"

    # Default for short titles/questions from subreddit.
    if "?" in text:
        return "help_request", "auto-labeled: question format"

    return "opinion_or_reaction", "auto-labeled: defaulted to opinion_or_reaction"

df["text"] = df["text"].apply(clean_text)
df = df[df["text"].str.split().str.len() >= 8].copy()
df = df.drop_duplicates(subset=["text"])

labels_and_notes = df["text"].apply(suggest_label)
df["label"] = labels_and_notes.apply(lambda x: x[0])
df["notes"] = labels_and_notes.apply(lambda x: x[1])

# Keep exactly the columns the notebook expects plus notes.
final_df = df[["text", "label", "notes"]].copy()

# Use 220 max for review, then we can trim to 200 if needed.
final_df = final_df.head(220)

final_df.to_csv(OUT_PATH, index=False)

print(f"Saved {len(final_df)} rows to {OUT_PATH}")
print()
print("Label counts:")
print(final_df["label"].value_counts())
print()
print("Label percentages:")
print((final_df["label"].value_counts(normalize=True) * 100).round(2).astype(str) + "%")
