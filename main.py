import os

TEXT = "it's 3pm and i'm empty. the water cooler just winked at me. refill me before this becomes a situationship."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
