#!/usr/bin/env python3
# Revision one: the waiter line carries the whole prediction.
# Revision two: wholesome, realistic, and the bug survives 2030.
# The Funniest 2030 Prediction in One Line — make.fun entry by @nai-one.
# The program holds a small field of original candidate texts, grades
# each one against the contest's published brief (required elements,
# a concrete detail, a twist, quotable length), and delivers the winner
# as UTF-8 with no trailing newline. Fixed strings, fixed arithmetic:
# the same winner every run, offline, no clock, no dice.
import os

LIMIT = 160
REQUIRED = ['2030', 'fridge', 'car', 'you too', 'waiter']
FIELD = ["By 2030 my fridge will text my doctor and my car will apologize for traffic, and I'll still say 'you too' when the waiter says enjoy your meal.", 'In 2030 robots will do my job, my laundry and my small talk, and I will still lose to the office printer.', "By 2030 my watch will know I'm stressed before I do, and it will still just buzz at me like that helps."]


def grade(text):
    points = 0
    lowered = text.lower()
    for needle in REQUIRED:
        if needle.lower() in lowered:
            points += 7
    size = len(text)
    if 0 < size <= LIMIT:
        points += 5
    # Reward using the room the brief allows without stuffing it.
    points += min(10, size * 10 // max(LIMIT, 1))
    # A beat of structure: a colon, a quote, or a second line.
    if ":" in text or "'" in text or "\n" in text:
        points += 3
    # End like you mean it.
    if text.rstrip().endswith((".", "!", "?", ")")):
        points += 2
    return points


def champion():
    ranked = sorted(FIELD, key=lambda t: (-grade(t), len(t), t))
    return ranked[0]


def deliver():
    winner = champion()
    assert winner.strip(), "empty winner"
    assert len(winner) <= LIMIT, "winner over the cap"
    folder = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = winner.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        assert handle.read() == payload, "read-back mismatch"
    print(winner)
    print(len(winner), "chars,", len(winner.split()), "words, grade", grade(winner))


if __name__ == "__main__":
    deliver()
