#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula — final-round entry.

Brief: one reusable fill-in subject-line formula plus one filled example,
under 40 words total (gate: 1-280 chars). Judged pairwise on practicality,
specificity, reusability, craft; the example must follow the formula exactly.

Round history lesson applied: peer proof + a specific number + a curiosity
gap was this entry's best-scoring pattern (R3); a too-clever dormant-asset
twist fell (R5). So the final keeps peer + number + curiosity, in a fresh
vertical with fresh wording, and nothing gimmicky that reads as spam.

Three ORIGINAL candidates drafted; only the sharpest is built:

1. CHOSEN — peer books a countable, high-value result fast, then offers the
   exact asset behind it:
   Formula: [Peer in city] booked [number] [result] in [time] — want the exact [asset]?
   Example: A Leeds dentist booked 31 implant consults in 6 weeks — want the exact ad?
   Why it wins: a busy stranger reads peer, city, number and timeframe at a
   glance; "31 implant consults" is concrete and valuable, not vague praise;
   "the exact ad" opens a curiosity gap with a low-friction yes; five
   obvious slots refill for any clinic, trade, salon or restaurant; the
   example mirrors the formula slot for slot, word for word.

2. REJECTED — pain-reduction variant:
   Formula: [Name], [peer] cut [pain] [number] in [time] — send the [breakdown]?
   Example: Priya, a Bristol physio cut no-shows 43% in 30 days — send the one-page breakdown?
   Why rejected: strong, but "cut no-shows 43%" needs a second glance to
   parse, the name slot adds a data dependency many senders lack, and a
   percentage feels softer than a countable booking result.

3. REJECTED — trigger-spotting variant:
   Formula: Saw [trigger]: [peer] fixed [pain] in [days] — want their [checklist]?
   Example: Saw your second clinic opening: a York vet fixed rota gaps in 9 days — want their checklist?
   Why rejected: the trigger is specific, but "fixed rota gaps" is vague
   about the payoff, the only number is days rather than a result, and
   trigger-plus-checklist angles are crowded in this field.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Peer in city] booked [number] [result] in [time] "
    "— want the exact [asset]?\n"
    "Example: A Leeds dentist booked 31 implant consults in 6 weeks "
    "— want the exact ad?"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
