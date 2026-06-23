import ast
import csv
from pathlib import Path
from collections import Counter

DATASET = Path("takemeter_dataset.csv")
BATCH_FILES = [
    "append_batch_01.py",
]

all_rows = []

for batch_file in BATCH_FILES:
    path = Path(batch_file)

    if not path.exists():
        print(f"Skipping missing file: {batch_file}")
        continue

    tree = ast.parse(path.read_text(encoding="utf-8"))

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "rows":
                    rows = ast.literal_eval(node.value)
                    all_rows.extend(rows)

seen = set()
clean_rows = []

for row in all_rows:
    text = row["text"].strip()
    label = row["label"].strip()
    notes = row.get("notes", "").strip()

    if not text:
        continue

    key = text.lower()

    if key in seen:
        continue

    seen.add(key)

    clean_rows.append({
        "text": text,
        "label": label,
        "notes": notes,
    })

with DATASET.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "label", "notes"])
    writer.writeheader()
    writer.writerows(clean_rows)

print(f"Rebuilt {DATASET} with {len(clean_rows)} rows.")

counts = Counter(row["label"] for row in clean_rows)

print("\nLabel counts:")
for label, count in counts.items():
    print(f"{label}: {count}")
