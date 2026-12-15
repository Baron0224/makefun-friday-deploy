#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Gate: program writes /output/entry.txt, UTF-8, 1-140 chars,
not only whitespace.

Judge criteria, in order:
1. A single line about deploying code on a Friday.
2. Humor: a clear joke that lands for people who deploy.
3. Originality: fresh, not a familiar deployment joke or
   stock phrasing.
4. Recognisability: anyone who has pushed code before the
   weekend gets it immediately.
5. Concision: lands quickly, no padding, inside 140 chars.

Design (v2, after round 2 ranked 695 at 55.5%): v1
redefined the "monitoring" status as staring at a graph
in a professional font. Clever, but quiet -- a gentle
redefinition with no weekend consequence in it. V2 names
the deploy with a specific clock time (Friday 4:59pm,
criterion 1) and a concrete artifact the deployer creates
against themselves: their own Monday 9am incident review,
booked before the build even went green. The self-booked
review is the turn (2): the deployer has already priced
in the failure while the deploy is still running. It
avoids the stock pager, revert and "never deploy on
Friday" jokes (3), anyone who has pushed before a
weekend recognizes the 4:59pm push instantly (4), and
the whole line lands in one breath (5).

Alternatives considered and rejected:
- A weekend PR titled "Revert: the Friday one" with three
  instant approvals: the approvals twist is fresh, but
  revert jokes are familiar territory (criterion 3).
- Version numbers shipping all weekend (v2.4.2, v2.4.3,
  a very quiet v2.4.4): dry, but echoes v1's quietness.
- A feature flag named do_not_touch_weekend: insider
  setup adds padding before the punchline (4, 5).
- The v1 monitoring line: kept out for the round-2
  reason above.
"""
import os

ENTRY = (
    "I deployed Friday at 4:59pm and booked my own Monday "
    "9am incident review before the build went green."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-140 chars, one line).
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    # Criterion self-check: the Friday push itself must be
    # named, so the line can never drift into a generic
    # production joke.
    assert "Friday" in ENTRY and "deployed" in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
