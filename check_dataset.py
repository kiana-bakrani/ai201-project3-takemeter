import pandas as pd
from pathlib import Path

path = Path("takemeter_dataset.csv")

if not path.exists():
    raise SystemExit("takemeter_dataset.csv not found.")

df = pd.read_csv(path)

print("\nDataset summary")
print("---------------")
print(f"Total examples: {len(df)}")

if "label" in df.columns:
    print("\nLabel counts:")
    print(df["label"].value_counts())

    print("\nLabel percentages:")
    print((df["label"].value_counts(normalize=True) * 100).round(2).astype(str) + "%")

print("\nColumns:")
print(list(df.columns))

print("\nFirst rows:")
print(df.head())
