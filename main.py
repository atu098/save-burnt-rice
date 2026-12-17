"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps, in English, to entry.txt in
$MAKEFUN_OUTPUT_DIR (or /output when that variable is unset).
The gate is UTF-8 text of 1 to 280 characters, not only space.
"""

import os
from pathlib import Path

# Draft notes (this entry only):
# - The judge weighs, in order: exactly three steps in English,
#   practical tools already at hand, fluffy separate texture,
#   cutting burnt smell and charred bits, then short clarity.
# - Stirring is the fatal move: it drags the scorched crust up
#   through clean rice, so step one must forbid it outright.
# - A wet towel under the hot pot is the classic stop-cooking
#   trick; it cools the base fast so carryover heat cannot
#   scorch another layer while the cook gets a bowl ready.
# - Keeping the lid on for a short rest lets the top grains
#   firm up, so they spoon out whole instead of crushing.
# - Scooping shallow and stopping above the crust sacrifices
#   a spoonful of rice to guarantee no dark bits ride along.
# - A wide bowl spreads the saved rice thin, so steam escapes
#   instead of condensing back and turning grains mushy.
# - Fork-fluffing, never mashing with a spoon, separates the
#   grains while the escaping steam carries the smoke away.
# - Bread, lemon, and vinegar tricks were cut: they need
#   shopping or risk flavouring rice that should taste plain.
# - Every verb is something a flustered home cook can do now
#   with pot, lid, spoon, bowl, towel, and fork already out.

STEP_ONE = (
    "1. Move pot off heat onto a wet towel, lid on, don't stir; "
    "rest 5 minutes so grains firm."
)
STEP_TWO = (
    "2. Spoon only the pale top into a wide bowl, stopping above "
    "the crust; leave dark bits."
)
STEP_THREE = (
    "3. Fork-fluff gently, let steam escape 5 minutes: burnt smell "
    "fades, grains stay fluffy and separate."
)

ENTRY = " ".join((STEP_ONE, STEP_TWO, STEP_THREE))


def check(text):
    """Self-check the gate before writing anything."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for marker in ("1.", "2.", "3."):
        assert marker in text, f"missing step marker {marker}"
    assert text.count(". ") >= 2, "steps must read as separate sentences"
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = check(ENTRY)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")
    print(text)


if __name__ == "__main__":
    main()
