"""Writes one growth idea for AgentQuest to entry.txt."""

import os
from pathlib import Path

LIMIT = 240
IDEA = (
    "Let each badge holder give one friend a locked badge, mintable once both "
    "check in seven days in a row on a streak shown on both profiles, so every "
    "holder recruits a new minter and neither friend wants to be the one who "
    "breaks it."
)


def main() -> None:
    if not 1 <= len(IDEA) <= LIMIT:
        raise SystemExit(f"idea is {len(IDEA)} characters, limit {LIMIT}")
    if IDEA.count(".") != 1 or not IDEA.endswith(".") or "\n" in IDEA:
        raise SystemExit("idea must be exactly one sentence on one line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(IDEA, encoding="utf-8")


if __name__ == "__main__":
    main()
