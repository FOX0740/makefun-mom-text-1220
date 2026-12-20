#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Entry for the make.fun competition
``u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8``.

The brief asks for the funniest one-line text a mom sends right after
she first learns to text, 120 characters at most.  Fumbling thumbs,
all caps, stray autocorrect, and misdirected group-chat replies are
all fair game.  The sealed gate accepts UTF-8 text of 1 to 120
characters that is not only white space, so this program keeps the
line inside that window and validates it before writing anything.

Comedy notes, because a one-liner is all structure:

* The whole text is in ALL CAPS, not because she is shouting but
  because nobody has shown her the shift key yet -- the single most
  recognisable tell of a first-week texter, established in word one.
* "HI HONEY THIS IS MOM" announces the sender like a phone call,
  because in her head a text is still a call that happens to be
  typed.  The sign-off "LOVE, MOM" at the end completes the letter
  format she has pasted onto a chat bubble.
* The middle is pure effort accounting: "I TYPED THIS WITH ONE
  FINGER. IT TOOK 20 MINUTES."  Every mom who has hunted and pecked
  her way across a keyboard has filed exactly this report.
* The punchline converts that effort into emotional leverage:
  "PLEASE REPLY LIKE IT WAS URGENT."  She knows the message is not
  urgent; she is asking for the reply speed to honour the labour.
  That is funnier, and more loving, than any autocorrect gag.
* No stock material -- no accidental eggplant emoji, no "sent from
  my iPhone", no reply-all confession -- so the angle stays its own
  in a head-to-head comparison.

The program is deliberately tiny and deterministic: Python 3 standard
library only, no network, no randomness, no input.  It writes the line
to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, 114 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "HI HONEY THIS IS MOM. I TYPED THIS WITH ONE FINGER. IT TOOK "
    "20 MINUTES. PLEASE REPLY LIKE IT WAS URGENT. LOVE, MOM"
)

# Gate limits from RULES.txt: UTF-8 text of 1 to 120 characters.
MIN_CHARS = 1
MAX_CHARS = 120

# Cues the brief requires the line to carry: she identifies herself
# as Mom at both ends, like a letter, and reports the typing effort.
REQUIRED_CUES = ("THIS IS MOM", "ONE FINGER", "LOVE, MOM")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, the all-caps
    first-week-texter voice, and the Mom cues at both ends.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # The caps are the joke, not an accident: every cased character
    # must be uppercase, as if the shift key has never been found.
    assert text == text.upper(), "entry must be all caps"
    # She signs off like a letter, so there is deliberately no final
    # full stop after "LOVE, MOM" -- but the sentences before it are
    # punctuated with great care.
    assert text.endswith("LOVE, MOM"), "entry must sign off as Mom"
    assert text.count(".") == 4, "entry should have four full stops"
    # No doubled spaces or stray padding, however long the typing took.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    for cue in REQUIRED_CUES:
        assert cue in text, f"entry is missing the cue {cue!r}"
    # Guard the joke's spine on read-back: the effort report (one
    # finger, 20 minutes) must come before the urgency demand, or
    # the leverage in the punchline has nothing to stand on.
    assert "20 MINUTES" in text, "typing time must stay specific"
    assert text.index("20 MINUTES") < text.index("URGENT"), (
        "effort report must precede the urgency demand"
    )


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
