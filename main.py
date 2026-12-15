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

Design: the stock Friday-deploy jokes are all "the pager
will find me" and "never deploy on Friday" -- the brief
scores those down on originality. This line picks the
quieter, truer picture: after the push, the deployer sets
their status to "monitoring", which is the professional
word for staring at a dashboard graph and hoping it stays
flat. The turn ("staring at a graph, but in a professional
font") redefines a status every deployer has worn (4) in
words nobody has used for it (3), and the whole joke is
complete in one breath (5).

Alternatives considered and rejected:
- "Deploying on Friday is my cardio: one push, and my
  heart does the rest until Monday" -- funny, but the
  heart-racing deployer is closer to stock.
- "Production is just staging with witnesses" -- a good
  line, but it is about production in general, not the
  Friday push itself (criterion 1).
- Any "see you Monday, pager" variant: the worn standard
  this contest exists to beat.
"""
import os

ENTRY = (
    "I deployed on Friday and set my status to "
    "'monitoring' — staring at a graph, but in a "
    "professional font."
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
