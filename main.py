#!/usr/bin/env python3
"""Write one funny excuse for leaving a message on read.

The entry is a single sentence built from three escalating excuses,
each one covering a different failure mode so the joke keeps moving
instead of repeating the same apology in different words.

First, "holding a rotisserie chicken with both hands" gives a
concrete physical reason for not typing. It is funnier than a vague
claim of being busy because the reader can picture the exact scene:
greasy hands, a whole chicken, and a phone that was opened at the
worst possible moment. The specificity sells the absurdity, and the
"both hands" detail closes the obvious loophole of replying with one
thumb while still sounding completely ridiculous.

Second, "my brain filed you under 'handled'" turns a memory failure
into a fake office process. The brain is treated like a clerk with a
filing cabinet, which makes the neglect sound systematic rather than
personal. That bureaucratic metaphor is the pivot of the sentence:
the problem was not that the message was ignored, but that it was
archived by an overconfident internal system.

Third, "I felt a strong emotion about it" explains why the filing
happened. Many people genuinely feel as if reacting emotionally to a
message counts as answering it, so the line lands as a confession
rather than an excuse. It also flatters the recipient a little: the
message mattered enough to trigger a feeling, just not enough to
trigger a reply, and that gap is where the comedy lives.

Together the three beats move from body, to brain, to heart, which
gives the sentence a tidy escalation and a satisfying final clause.
The opening "Sorry" keeps the tone apologetic instead of defensive,
so the whole thing reads as charming honesty about a relatable flaw
rather than a shrug. The result stays well under the character
limit, needs no setup, and works as a standalone one-sentence entry.

This module is deterministic and uses only the Python standard
library. It validates the entry before writing it, creates the
output directory if needed, and writes the sentence with no trailing
newline so the output file contains exactly the entry and nothing
else.
"""

from pathlib import Path

ENTRY = (
    "Sorry, I opened it while holding a rotisserie chicken with both "
    "hands and then my brain filed you under 'handled' because I felt "
    "a strong emotion about it."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def validate(text: str) -> str:
    """Return ``text`` unchanged if it is a valid one-sentence entry.

    Raises:
        ValueError: If the text is empty, has leading/trailing
            whitespace, is longer than 240 characters, spans more than
            one line, uses repeated spaces, tabs, or control
            characters, or is not exactly one sentence.
    """
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces only")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    terminators = [char for char in text if char in ".!?"]
    if len(terminators) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    """Validate the entry and write it to ``/output/entry.txt``."""
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # write_bytes guarantees no newline translation is ever appended.
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
