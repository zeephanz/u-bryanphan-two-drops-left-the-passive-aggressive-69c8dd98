import os
os.makedirs("/output", exist_ok=True)
note = "Please do not touch the exhibit: two drops of coffee, preserved by an anonymous colleague who clearly believes refilling is a spectator sport."
assert 1 <= len(note) <= 180
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(note)
