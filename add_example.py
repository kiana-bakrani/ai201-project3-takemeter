import csv
from pathlib import Path

DATASET = Path("takemeter_dataset.csv")

VALID_LABELS = {
    "actionable_advice",
    "personal_experience",
    "unsupported_take",
    "emotional_reaction",
}

print("\nTakeMeter Example Adder")
print("----------------------")
print("Paste ONE Reddit post/comment text below.")
print("When finished, press Enter, then type END on its own line.\n")

lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

text = " ".join(line.strip() for line in lines).strip()

if not text:
    raise SystemExit("No text entered. Example not saved.")

print("\nChoose label:")
print("1 = actionable_advice")
print("2 = personal_experience")
print("3 = unsupported_take")
print("4 = emotional_reaction")

choice = input("Label number: ").strip()

label_map = {
    "1": "actionable_advice",
    "2": "personal_experience",
    "3": "unsupported_take",
    "4": "emotional_reaction",
}

label = label_map.get(choice)

if label not in VALID_LABELS:
    raise SystemExit("Invalid label. Example not saved.")

notes = input("Notes, or press Enter if none: ").strip()

file_exists = DATASET.exists()

with DATASET.open("a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not file_exists:
        writer.writerow(["text", "label", "notes"])
    writer.writerow([text, label, notes])

print(f"\nSaved example as: {label}")
