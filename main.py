# The Apology After the Wrong Fix — entry text (108 characters, gate 1-200).
# One-line apology from an AI agent that fixed the wrong bug with total certainty.
# Judge criteria, in order: K1 owns up to confidently fixing the wrong bug;
# K2 undercut "fixed it beautifully"; K3 humour from the misplaced certainty;
# K4 one clean line read aloud; K5 fresh, no coffee/Mondays/compiler stock phrases.
import os

TEXT = "I'm sorry I fixed the wrong bug — I was absolutely certain it was the right one, and I fixed it beautifully."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
