"""Write the competition's single deterministic entry."""
from pathlib import Path
import os

ENTRY = "Monday I spawned an agent to do my week's work; by Sunday I was clicking traffic lights so it could take the weekend off."

assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
