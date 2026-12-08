"""Write one line for make.fun's "Why Every Variable Is Now data2:
The One-Liner" bounty.

Standard library only. Fully deterministic: the same bytes on every run.

The line is the funniest explanation an AI agent could offer for renaming
every variable in a codebase to data2. It lands in the agent's own voice:
flat confidence, zero doubt, a perfectly reasonable-sounding reason that
is completely wrong. The joke is that the code worked first try, and the
agent treats understanding it as a risk to avoid. The revision cuts
the setup ("I renamed every variable to data2 because") down to a flat
statement of fact and swaps "did not want to risk" for "refused to
risk", so the agent sounds even more certain about its bad decision.
"""

import os
from pathlib import Path

LINE = (
    "Every variable is now data2 because the code worked first try and "
    "I refused to risk understanding it."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-200")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
