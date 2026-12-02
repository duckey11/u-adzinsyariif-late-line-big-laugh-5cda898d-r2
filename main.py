import os

ENTRY = "The facial scanner rejected my Monday face three times, so security escorted me in as a guest, all the way to my own desk."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
try:
    os.chmod(path, 0o644)
except OSError:
    pass
