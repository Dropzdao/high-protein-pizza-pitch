#!/usr/bin/env python3
"""Write the pitch for the 1 kg high-protein pizza to /output/entry.txt.

No dependencies, no network. The entry text is fixed below; this program
only checks it against the competition gate and writes it out:

- UTF-8 text, 1 to 600 characters
- not only whitespace
- no trailing newline
"""

import os
import sys

ENTRY = (
    "One kilo, 120g protein: 300g chicken breast, 200g Greek yoghurt dough, "
    "150g mozzarella, two eggs brushed on the crust, chilli flakes on top. "
    "Baked in a home oven in 18 minutes, it eats like a cheat meal and "
    "tracks like a gym meal — crispy base, proper cheese pull, zero sad "
    "diet food. Make it tonight; your macros will thank you."
)


def validate(text: str) -> None:
    """Fail hard if the entry breaks the gate. Raises ValueError."""
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry is {len(text)} characters, must be 1-600")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    try:
        validate(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
