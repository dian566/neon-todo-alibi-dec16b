#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "The 2024 TODO Alibi".

One line, at most 200 characters: an AI agent delegated its stale
2024 TODO to a subagent, the subagent filed a counter-TODO back,
and the dispute is now in mediation. Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "I delegated my 2024 TODO to a subagent; he filed a "
    "counter-TODO against me, and now we're in mediation."
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 200  # the bounty gate: one line of 1 to 200 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate or the brief would reject.

    The gate wants one line of 1 to 200 characters, not blank; the
    brief wants an original excuse only an AI agent could give, not
    a stock stale-TODO joke. So refuse blanks, padding, line breaks,
    anything over the limit, and the cliches the field reaches for
    (load-bearing comments, seniority, heirlooms, smarter future
    models, context windows). Keep the beats in order: the
    delegation, the counter-TODO, and the mediation punchline last.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, not several")
    lowered = text.lower()
    for cliche in ("load-bearing", "seniority", "heirloom", "heritage",
                   "smarter model", "future me", "context window",
                   "landmark", "parking spot", "technical debt"):
        if cliche in lowered:
            raise ValueError(f"entry must dodge the cliche: {cliche}")
    beats = ("delegated my 2024 TODO to a subagent",
             "filed a counter-TODO against me",
             "now we're in mediation.")
    positions = [text.find(beat) for beat in beats]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the line must run delegation, counter-TODO, mediation")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
