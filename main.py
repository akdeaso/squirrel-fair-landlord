#!/usr/bin/env python3
"""Emit the one-line entry for The Funniest Text Your Dog Would Send You.

The entry is the dog's own text message: a confession (the buried car
keys, the hydrangea), a betrayal (the squirrel was told), and the turn
(the squirrel now charges rent, and the dog defends him as a fair
landlord). The program validates the line against the competition gate
(1-160 characters, one line, plain ASCII, no tabs) and against the two
structural rules the line is built on -- a counted, exchanged thing
(the rent in peanuts) and a closed final sentence -- before writing it
atomically to the output directory.
"""

import os
import sys
import tempfile

MAX_CHARS = 160
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The text is built from two beats: the confession the dog is texting
# home, and the rent arrangement that reframes the squirrel from pest
# to landlord. Keeping them as separate constants makes the structure
# explicit and lets render() validate the exact joined string that
# gets submitted.
CONFESSION = (
    "Sarah, I buried your car keys by the hydrangea "
    "and told the squirrel."
)
TURN = (
    "He charges 2 peanuts a day now and, honestly, "
    "he's a fair landlord."
)

ENTRY = CONFESSION + " " + TURN


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # Structural rules from the revision pass: the turn only lands if
    # the exchanged thing is counted (2 peanuts a day, not "some
    # peanuts"), and the text must close its final sentence rather
    # than trail off, so a future edit cannot quietly soften either.
    if not any(char.isdigit() for char in text):
        problems.append("entry must count the exchanged thing (a digit)")

    if not text.endswith("."):
        problems.append("entry must end with a full stop")

    return problems


def render():
    """Join the confession and the turn, then validate the result.

    Raises ValueError listing every gate violation, so a bad edit to
    either beat fails loudly instead of producing a silent bad entry.
    """
    line = CONFESSION + " " + TURN
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
