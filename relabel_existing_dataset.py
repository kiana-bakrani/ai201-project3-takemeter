import pandas as pd
from pathlib import Path

path = Path("takemeter_dataset.csv")
df = pd.read_csv(path)

def relabel(row):
    text = str(row["text"]).lower()
    old = row["label"]

    # Keep direct advice and personal stories.
    if old == "actionable_advice":
        return "actionable_advice"

    if old == "personal_experience":
        # If the post is mainly asking for input, move it to help_request.
        if any(phrase in text for phrase in [
            "does anyone have any advice",
            "can you tell me",
            "any tips",
            "would appreciate any insight",
            "what should i focus on",
            "how do i",
            "should i",
            "do people really",
            "has anyone",
            "anyone been through",
        ]):
            return "help_request"
        return "personal_experience"

    # Convert old unsupported/emotional categories into the new broader label,
    # unless the post is mainly asking for help.
    if old in {"unsupported_take", "emotional_reaction"}:
        if any(phrase in text for phrase in [
            "does anyone have any advice",
            "can you tell me",
            "any tips",
            "would appreciate any insight",
            "what should i focus on",
            "how do i",
            "should i",
            "do people really",
            "has anyone",
            "anyone been through",
            "need help",
        ]):
            return "help_request"
        return "opinion_or_reaction"

    return old

df["label"] = df.apply(relabel, axis=1)

df["notes"] = df["notes"].fillna("").astype(str) + "; relabeled after real-data taxonomy revision"

df.to_csv(path, index=False)

print("Updated labels.")
print(df["label"].value_counts())
