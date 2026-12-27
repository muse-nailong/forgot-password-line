import os

ENTRY = "I forgot my password again, which is impressive considering I reset it yesterday to something 'unforgettable.'"

assert len(ENTRY) <= 180
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
