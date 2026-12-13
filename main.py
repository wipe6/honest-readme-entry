import os

entry = """It works, nobody fully knows why, and the one person who did has left the company."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
