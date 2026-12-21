"""Translate a full pre-3.13.0 object ID without publishing the original list."""
from hashlib import sha256
from pathlib import Path
import re

if __name__ == "__main__":
    source = input("Full historical object ID: ").strip().lower()
    if not re.fullmatch("[0-9a-f]{40}", source):
        raise SystemExit("A full 40-digit historical object ID is required.")
    index = Path(__file__).with_name("history-3.13.0.tsv")
    key = sha256(source.encode("ascii")).hexdigest()
    matches = [line.split()[1] for line in index.read_text(encoding="ascii").splitlines()
               if line.startswith(key + "\t")]
    if len(matches) != 1 or not re.fullmatch("[0-9a-f]{40}", matches[0]):
        raise SystemExit("No unique published successor. Check the original source.")
    print(matches[0])
