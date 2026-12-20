"""The funniest excuse for calling in sick, written verbatim for the judge.

Final-round rewrite: the body as a device stuck mid software update —
fever percentage, buffering voice, and the quoted system warning as
the punchline. A fresh angle, no stock sick-note machinery.
"""

import os

# 153 of the 160 characters the gate allows; one line, no second line.
# Runner-up was the body playing the shutdown sound; the update warning
# escalates better and lands as a quoted punchline, so this one stays.
ENTRY = "Sorry, I can't come in — my body is mid software update: fever at 47%, voice buffering, and it keeps warning 'do not turn off or restart until tomorrow.'"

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
