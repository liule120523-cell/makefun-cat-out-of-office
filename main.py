"""Cat's Out-of-Office.

Writes one line, at most 200 characters, to entry.txt in the output
directory: the out-of-office auto-reply a cat sets up while its owner
is away on vacation.

Craft, from this bounty's judge brief (fit the subject first, then a
genuine laugh, then a voice that sounds like a cat rather than a
generic office worker, then a quick clean payoff, then freshness)
and the pattern of strong one-line entries in similar object-voice
bounties (first person, concrete specific details, a reversal at the
end): the reply opens as a formal auto-reply naming the human's
return day, the middle lists three concrete things only the cat at
home could report -- his passport, his left shoe, and the exact
center of his clean laundry -- and the closing reversal reveals
where all three are: under the cat. Saturated angles in this field
(sitting on the keyboard, knocking things off the desk, tuna,
sunbeam, acting manager, treats, deleting the inbox, 3 a.m.
zoomies) are avoided.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "Auto-reply from the cat: my human is away until Monday and I "
    "cannot help, but I have found his passport, his left shoe, and "
    "the exact center of his clean laundry \u2014 all under me."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # Fit first, per the brief: an auto-reply, from the cat, with the
    # human away and a return day named.
    if not entry.startswith("Auto-reply from the cat:"):
        raise ValueError("entry must open as the cat's auto-reply")
    if "my human is away until Monday" not in entry:
        raise ValueError("entry must name the human's return day")
    # Concrete specifics only the cat at home could report, in order:
    # passport, left shoe, then the exact center of the clean laundry.
    details = ("his passport", "his left shoe",
               "the exact center of his clean laundry")
    for detail in details:
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    positions = [entry.index(detail) for detail in details]
    if positions != sorted(positions):
        raise ValueError("entry details must run passport, shoe, laundry")
    if len(set(positions)) != len(details):
        raise ValueError("entry details must each appear once, in place")
    # One clean payoff only: a single em dash carries the reversal,
    # so the joke lands once instead of trailing off.
    if entry.count("\u2014") != 1:
        raise ValueError("entry must carry exactly one em-dash reversal")
    # Closing reversal: everything found is under the cat.
    if not entry.endswith("\u2014 all under me."):
        raise ValueError("entry must end on the under-me reversal")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
