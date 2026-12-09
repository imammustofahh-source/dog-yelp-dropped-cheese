"""Five Stars, Would Lick Again: write the dog's Yelp review to entry.txt."""
import os
from pathlib import Path

ENTRY = "★★★★★ The dropped cheese was warm, the floor was clean, and nobody said 'leave it' for 9 whole seconds; I would lick this restaurant again."

# One concrete scene (warm dropped cheese on a clean floor), one specific
# count (9 whole seconds), and the would-lick-again turn as the verdict.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
