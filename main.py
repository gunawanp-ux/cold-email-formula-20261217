"""A reusable cold email formula any sales team can copy, fill, and send."""

import os

# Structure: three subject variants (curiosity / proof / direct),
# a two-line opener built on one observed trigger, one soft CTA with
# an easy no, and a follow-up that adds value instead of nagging.
# Every placeholder is bracketed so a rep fills three blanks and sends.
ENTRY = """SUBJECT (pick one):
1. Quick idea for [Company]'s [pain point]
2. How [similar company] cut [metric] by [X%] in [timeframe]
3. [First name], worth a look?

OPENER:
Hi [First name] — saw [Company] just [trigger: hired / launched / expanded]. Teams at that stage usually hit [specific pain point] right about now.
We help [type of team] fix that with [product in 5 words], without [common objection: new headcount / a rip-and-replace].

PROOF (one line):
[Similar company] went from [before] to [after] in [timeframe].

CTA:
Open to a 15-minute look at how it'd work for [Company]? If it's not a fit, I'll close the loop — no follow-up spam, promise.

— [Your name], [role]

FOLLOW-UP (3 days later):
Hi [First name], floating this back up with something useful: [one tip / teardown / benchmark for their situation]. Want me to send the 2-minute version, or should I check back next quarter?

P.S. Not your area? A forward to whoever owns [pain point] earns you my eternal gratitude."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, limit is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
