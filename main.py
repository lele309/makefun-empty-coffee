import os

TEXT = "u up? it's 3pm, i'm empty, and the water cooler is starting to look like a personality. refill me before i develop hobbies."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
