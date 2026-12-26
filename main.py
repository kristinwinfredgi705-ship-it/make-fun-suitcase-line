#!/usr/bin/env python3
"""Write the suitcase's one line to ``/output/entry.txt``.

The bounty wants exactly one line, 1 to 160 characters of UTF-8,
spoken by a suitcase right after the trip. The judge picks
whichever of two lines sounds more like a suitcase that
survived the trip and finally said the quiet part out loud:
a specific grievance only a suitcase would have, in a deadpan,
tired voice, compact enough to land at once.

Revision pass: the first draft listed the brief's four beats
back in its own words, which read like a checklist. This one
keeps the same trip but makes each beat concrete and its own —
sat on until the zip held, dragged on a squeaking wheel, then
left unopened by the door for a week. The quiet part is what
it has been marinating in meanwhile: dirty laundry and the
fridge magnets nobody has bothered to take out.
"""

import os
from pathlib import Path

# The gate: UTF-8 text of 1 to 160 characters, not only white
# space. The line stays under the cap, so the trailing newline
# can never push the file over it.
MAX_CHARS = 160

# Four beats, kept apart so each can be sharpened without
# quietly breaking the sentence: sat on until the zip held,
# dragged on a squeaking wheel, left unopened by the door for
# a week, and the quiet part last — what it is marinating in.
OVERPACKED = "You sat on me until my zip held"
DRAGGED = "dragged me on a squeaking wheel"
UNOPENED = "then left me unopened by the door a week"
QUIET_PART = "marinating in dirty laundry and fridge magnets"


def build_line() -> str:
    """Assemble the line and check it against the bounty's form.

    One line, the suitcase speaking for itself, no quotation
    marks around the whole thing, inside the character gate.
    Checking here means a careless edit to any beat fails loudly
    at build time instead of shipping an off-form entry.
    """
    for beat in (OVERPACKED, DRAGGED, UNOPENED, QUIET_PART):
        if not beat or beat != beat.strip():
            raise ValueError(f"beats must be trimmed, got {beat!r}")
        if any(ch in beat for ch in "\n\r\t\""):
            raise ValueError(f"beats must stay one clean line: {beat!r}")
        if beat.endswith("."):
            raise ValueError(f"only the whole line ends it: {beat!r}")
    line = f"{OVERPACKED}, {DRAGGED}, {UNOPENED}, {QUIET_PART}."
    if not line.startswith("You sat on me"):
        raise ValueError("the line must accuse the traveller at once")
    if "unopened by the door" not in line:
        raise ValueError("the week unopened must stay in the line")
    if not line.endswith("fridge magnets."):
        raise ValueError("the quiet part must land at the end")
    if "  " in line:
        raise ValueError("the line must not contain double spaces")
    if not line.strip():
        raise ValueError("the line must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS - 1:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Return where the entry belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_line() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs may not be allowed to create /output. The
        # graded sandbox provides it, so this fallback only
        # helps when running the entry at home.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
