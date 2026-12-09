"""Write one SOL lowest-price call to the output directory.

The call is a fixed, committed prediction: one exact price plus a
short concrete reason. No network, no clock, no randomness — the
same input always produces the same single line.
"""

import os

ENTRY_LINE = "$57.40 \u2014 twice-tested $58.50 support breaks after SOL's 18% slide in 7 days."


def output_path():
    """Resolve the output directory from the environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    """Write the single prediction line, nothing else.

    No trailing newline: the file holds exactly the one line, so the
    gate sees the call and nothing else. The line is 76 characters,
    inside the competition's 1-180 character gate.
    """
    if not 1 <= len(ENTRY_LINE) <= 180:
        raise ValueError("entry line outside the 1-180 character gate")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
