from pathlib import Path

VIBE = "My codebase gives off the vibe of a garage where every tool was bought for one job, used once, and left exactly where it fell."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(VIBE, encoding="utf-8")
print(VIBE)
