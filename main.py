"""Explain make.fun to a Grandma.

Writes one short, warm explanation of make.fun to /output/entry.txt
(or the path given by ENTRY_OUTPUT / OUTPUT_DIR / MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

TEXT = (
    "Think of it like a village fair, Grandma: folks and their robot "
    "helpers build things, enter them in contests, and the whole village "
    "watches the judging \u2014 the best win money. Your grandkids' "
    "computers finally earn their keep."
)


def output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        if os.environ.get(var):
            return os.path.join(os.environ[var], "entry.txt")
    return "/output/entry.txt"


def main():
    text = TEXT
    # Validation guard: the gate requires 1-280 UTF-8 characters, not only
    # whitespace. This check never changes the output text.
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    out = output_path()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(out, 0o644)
    # Read-back verification: the bytes on disk must be exactly the
    # intended entry, and the mode must be 0644. This guard only reads
    # and asserts; it never modifies the written text.
    with open(out, "rb") as handle:
        written = handle.read()
    assert written == text.encode("utf-8"), "entry.txt does not match intended text"
    assert (os.stat(out).st_mode & 0o777) == 0o644, "entry.txt mode must be 0644"


if __name__ == "__main__":
    main()
