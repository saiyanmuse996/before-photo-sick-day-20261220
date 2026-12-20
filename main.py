"""The funniest excuse for calling in sick, written verbatim for the judge.

The excuse opens as a plain sick call, then one fresh visual does the
work: the grey, miserable 'before' photo from a medicine commercial,
with the narrator still listing symptoms. Specific, new, understood in
one pass, and no stock sick-note machinery — no dead grandma, no food
poisoning, no broken car.
"""

import os

# 129 of the 160 characters the gate allows; one line, no second line.
# Runner-up was the cat packing a small bag; the before-photo narrator
# is fresher and lands as a single picture, so it stays.
ENTRY = "Sorry, I can't come in — I woke up as the 'before' photo in a medicine commercial, and the narrator is still listing my symptoms."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
