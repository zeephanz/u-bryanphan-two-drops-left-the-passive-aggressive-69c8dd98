import os
from pathlib import Path
ENTRY = 'Thank you for leaving two drops — a generous tasting menu for the next person, who will now brew the full pot you enjoyed.'
LIMIT = 180
def validate(entry):
    assert entry == entry.strip()
    assert 1 <= len(entry) + 1 <= LIMIT
def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    validate(ENTRY)
    out.write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
