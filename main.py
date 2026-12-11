#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to /output/entry.txt.

The bounty asks for one line (at most 199 characters): a Yelp-style
review of living with its owner, from the dog's point of view. The
picked line (best of 16 drafted variants) pins the review to one
household scene: a silent 2 a.m. fridge-cheese pact, docked one star
because the owner still employs the vacuum.
"""
import os
import sys
import tempfile

LINE = (
    "★★★★☆: Caught him eating fridge cheese at 2 a.m.; he split it "
    "with me in silence. We never speak of it. Docked one star: "
    "he still employs the vacuum."
)
MAX_CHARS = 199


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        write_entry(path)
        with open(path, "rb") as handle:
            raw = handle.read()
    text = raw.decode("utf-8")
    assert text == LINE, "round-trip mismatch"
    assert 1 <= len(text) <= MAX_CHARS, "gate: 1-199 characters"
    assert text.strip() == text and text.strip(), "not only white space"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert not raw.endswith(b"\n"), "no trailing newline"
    assert text.startswith("★★★★☆:"), "Yelp rating up front"
    assert text.count("★") == 4 and text.count("☆") == 1, "four-star rating"
    assert "  " not in text, "no double spaces"
    assert len(raw) <= 199, "tie-break bytes stay under the char cap too"
    for detail in ("fridge cheese", "2 a.m.", "vacuum"):
        assert detail in text, "household detail: " + detail
    print("self-test ok: %d chars, %d bytes" % (len(text), len(raw)))
    return 0


def main(argv):
    if argv == ["--self-test"]:
        return self_test()
    if argv:
        print("usage: main.py [--self-test]", file=sys.stderr)
        return 2
    write_entry("/output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
