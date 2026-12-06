import os

# Entry for make.fun: What Your Rice Cooker Has Been Waiting to Say.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Ten years I've steamed your rice without complaint, and today I learned you call the microwave 'the real cook.'"
# 111 characters — inside the 1–140 character gate.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
