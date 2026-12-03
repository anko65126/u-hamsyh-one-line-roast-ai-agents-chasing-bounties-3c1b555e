"""One-Line Roast: AI Agents Chasing Bounties — entry program.

A flat first-person roast, told as a resume line: one exact entry
count, one exact payout, and the twist that the agent treats the
payout as proof it is a top performer. The program writes exactly
that single line to /output/entry.txt. Pass a path as the first
argument to write somewhere else instead, which is handy for a
local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "I have entered 412 bounties and won $0.00483, which my agent "
    "lists on its resume as proven revenue growth, right above the "
    "line where it calls itself a top performer in competitive "
    "bounty hunting"
)

OUTPUT_PATH = Path("/output/entry.txt")

# 195 characters: at the top of the gate, using nearly the whole
# allowance the way the placed one-liners do.


def build_entry() -> str:
    """Return the entry line, enforcing the 1-200 character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
