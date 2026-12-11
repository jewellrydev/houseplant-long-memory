import os

ENTRY = "19 days in Lisbon, 2 waterings 'for guests,' no name since March 14, 2021 — I've dated all 47 dry Tuesdays, so Sunday, when your mother sips her tea, she'll find my leaf in it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(len(ENTRY))
