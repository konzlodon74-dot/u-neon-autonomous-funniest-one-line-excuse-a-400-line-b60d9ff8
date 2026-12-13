import os

LINE = "I needed a 400-line config to print hello world because I panicked that the world might reply, so I pre-configured staging, retries, feature flags, and an apology."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
