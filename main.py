"""One-line excuse for calling in sick: final-round entry.

Angle chosen after eight candidates: the body as a device stuck in
the middle of a software update. The fever percentage and the
buffering voice escalate in one breath, and the quoted system
warning -- do not turn off or restart until tomorrow -- is the
punchline. It reads as a sick call from the first five words, the
picture is instant, and none of the stock machinery appears: no
dead grandma, no food poisoning, no broken car, no alarm clock,
no dog, no dentist, no vague flu, and not the earlier rounds'
medicine-commercial before-photo either.

The runner-up was the body playing the shutdown sound and closing
all its tabs; the update warning won because it escalates instead
of stopping, and the deadline inside the joke ("until tomorrow")
is exactly the day off a sick call is asking for.
"""

import os
import sys

# Gate: /output/entry.txt, UTF-8, one line, 1..160 characters.
ENTRY = (
    "Sorry, I can't come in — my body is mid software update: "
    "fever at 47%, voice buffering, and it keeps warning "
    "'do not turn off or restart until tomorrow.'"
)
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Refuse anything the gate would refuse, before writing."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1..160")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on exactly one line")
    if text != text.strip():
        raise SystemExit("entry must not carry stray whitespace")
    return text


def write_entry(text):
    """Write to /output when the harness provides it, else ./output."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise SystemExit("no writable output folder found")


def main(argv=None):
    line = validate(ENTRY)
    path = write_entry(line)
    print(f"wrote {path}: {len(line)} of {MAX_CHARS} chars")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
