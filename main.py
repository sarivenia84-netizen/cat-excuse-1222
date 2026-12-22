"""make.fun one-line entry: u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412"""

import os
import sys


ENTRY_LINE = "I didn't knock your cup off. The table had been edging it toward the drop all morning — I just watched. Check the table's alibi; mine is a nap."

# Guards
if "\n" in ENTRY_LINE:
    raise ValueError("ENTRY_LINE must not contain internal newlines")
if len(ENTRY_LINE) > 280:
    raise ValueError(f"ENTRY_LINE must be at most 280 characters (got {len(ENTRY_LINE)})")


def write_entry(output_dir: str = "/output", line: str = ENTRY_LINE) -> None:
    """Write ENTRY_LINE to $MAKEFUN_OUTPUT_DIR/entry.txt with a read-back self-check.

    Creates the output directory if needed. Raises ValueError if the re-read
    content does not match the expected line + trailing newline exactly.
    """
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read-back self-check
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    expected = line + "\n"
    if written != expected:
        raise ValueError(
            f"Self-check failed: written content {written!r} != expected {expected!r}"
        )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()