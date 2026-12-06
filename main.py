"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt, byte-exact, with no trailing newline. Standard library
only; the output is fully deterministic.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $41,942: ETF outflows ran ten straight "
    "days near $4.18 billion, the flow has not turned, and the close slips "
    "under the $42,000 low that held on 4 December."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert not ENTRY.endswith("\n"), "entry must have no trailing newline"
    assert ENTRY.count("$") == 3, "entry holds $41,942, $4.18bn and $42,000"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
