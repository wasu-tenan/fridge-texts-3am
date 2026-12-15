"""Write the fridge's 3am text to entry.txt.

The entry is one short message: dry, slightly needy, and observant
about what the kitchen looks like after midnight. It is built from
counted specifics -- a timestamp, ageing leftovers, the last sip of
milk, and the condiments the owner whispers at -- so the joke lands
without any explanation.
"""

import os
from pathlib import Path


# The text the fridge sends. Kept as one plain string so the exact
# wording and length are easy to check against the 1-160 gate.
FRIDGE_TEXT = (
    "3:12am. Leftover rice: day 4. Milk: 1 sip. "
    "You just whispered 'there's nothing' to 14 condiments "
    "and a pickle from March. I'm trying, babe."
)


def output_path() -> Path:
    """Return where entry.txt belongs, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Write the fridge text, creating the output directory if needed."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(FRIDGE_TEXT, encoding="utf-8")
    print(f"wrote {len(FRIDGE_TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
