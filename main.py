from pathlib import Path

LINE = "it's 3pm and i'm empty. the water cooler just winked at me. refill me before this becomes a situationship."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
