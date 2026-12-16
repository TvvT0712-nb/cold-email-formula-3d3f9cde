"""Write the cold-email formula entry text to the output directory.

Single-file, deterministic, no network, no inputs: the judged artifact is
the formula itself, held to the competition's 1000-character gate.
"""

import os

FORMULA = """SUBJECT — pick one:
1. saw {trigger} at {Company}
2. how {Peer} fixed {pain}
3. {pain} at {Company}?
4. idea, not a pitch

EMAIL:
Hi {Name} — saw {trigger} at {Company}. That usually makes {pain} harder to ignore, and it quietly costs {cost}.

{Product} helps similar teams fix that without {hassle}: {Peer} {result}.

Reply "send" and I'll share the breakdown, adapted to {Company}. No call, no deck.

— {Sender}

FOLLOW-UP — day 3, same thread:
{Name}, one useful bit either way: {tip}. That's the first move {Peer} made.

Want the rest? Reply "send" — or point me to who owns {pain} and I'll ask them instead.

FILL ONCE, ANY PRODUCT:
{trigger} = hire, launch, funding, expansion, their post. {pain} = costly problem, in their words. {cost} = hours, money or customers it eats. {Product} = yours, three words. {hassle} = what they fear changing. {Peer} + {result} = similar customer, real change ("cut churn 31% in 60 days"). {tip} = one line usable today.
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
