"""Write the cold-email formula entry text to the output directory.

Deterministic and offline: the judged artifact is the formula itself,
held to the competition's 1000-character gate, revision after round 1.
"""

import os

FORMULA = """SUBJECTS — pick one (fill 7 blanks, send):
1. {trigger} at {Company}
2. how {Peer} fixed {pain}
3. idea for {Company}
4. {pain} yet, {Name}?
5. {Peer} → {result}

EMAIL:
Hi {Name} — saw {trigger} at {Company}. Teams at that stage usually hit {pain} first. Is it on your plate yet?

{Peer} had it too, then {result} with {Product} — and no {hassle} required.

Want the 3-line version of how? Reply 1 and I'll send it; reply 2 and I'll close the loop.

— {Sender}

FOLLOW-UP 1 — day 3, same thread:
{Name}, useful either way: {tip}. That's step one of what {Peer} did. Want step two? Reply 1.

FOLLOW-UP 2 — day 8, last one:
I'll stop here, {Name}. If {pain} sits with someone else, who should I ask? One name and I'm gone.

FILL IN 60 SECONDS:
{trigger} hire/launch/funding/post you saw · {pain} costly problem, their words · {Peer}+{result} similar customer, real numbers ("cut churn 31% in 60 days") · {Product} yours, 3 words · {hassle} change they fear · {tip} one line usable today.
"""


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; fall back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = FORMULA
    assert 1 <= len(text) <= 1000, len(text)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
