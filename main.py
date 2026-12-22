#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

Writes one line to entry.txt in the output directory. Most pajama
excuses blame laziness, laundry, or a cat asleep on the jeans. This
one blames continuity. The same delivery driver has handed over
parcels at this door three times this week, and every time the
pajamas were part of the handover. They are, by now, a recognised
uniform. Turning up in jeans on day four would not look more
dressed; it would look like something had changed, and something
changing invites a question at the door, and a question at the door
invites a conversation, and nobody ordered a conversation. The
pajamas stay on so the driver can keep pretending this is normal,
which is the kindest arrangement either of them has, and the only
one that gets the parcel handed over in under ten seconds.
"""
import os
from pathlib import Path

LINE = (
    "The delivery driver has seen me in these pajamas three times "
    "this week; putting on jeans now would only start a conversation "
    "neither of us wants."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
