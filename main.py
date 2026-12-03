import os

TEXT = "Your boss praises your loyalty for 5 years, then replaces you in 5 days with someone cheaper who Googles everything you knew."

assert 1 <= len(TEXT) <= 200, "gate: entry must be 1-200 chars"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "gate: exactly one sentence"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
