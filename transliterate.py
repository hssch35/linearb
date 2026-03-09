"""
Linear B Transliterator
-----------------------
Converts hyphen-separated transliteration to Linear B glyphs.

Usage:
  python transliterate.py wa-na-ka
  python transliterate.py "wa-na-ka po-ti-ni-ja te-o"
  python transliterate.py          (interactive mode)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from data.syllabary import TRANSIT_TO_GLYPH, KNOWN_WORDS


def transliterate(text: str) -> tuple[str, list[str]]:
    """
    Convert a transliteration string to Linear B glyphs.

    Input:  one or more space-separated words, each word hyphen-delimited syllables
            e.g. "wa-na-ka" or "wa-na-ka po-ti-ni-ja"
    Returns: (glyph_string, list_of_unknown_syllables)
    """
    words = text.lower().strip().split()
    glyph_words = []
    unknown = []

    for word in words:
        syllables = word.split("-")
        glyphs = []
        for syl in syllables:
            syl = syl.strip()
            if not syl:
                continue
            if syl in TRANSIT_TO_GLYPH:
                glyphs.append(TRANSIT_TO_GLYPH[syl])
            else:
                glyphs.append(f"[{syl}?]")
                unknown.append(syl)
        glyph_words.append("".join(glyphs))

    return " ".join(glyph_words), unknown


def lookup(word: str) -> tuple[str, str, str] | None:
    """Return (greek, romanised, meaning) if word is in the known lexicon."""
    return KNOWN_WORDS.get(word.lower().strip())


def process(text: str) -> None:
    glyphs, unknown = transliterate(text)
    print(f"\n  {glyphs}")

    # Show known word info for single-word lookups
    words = text.lower().strip().split()
    for word in words:
        info = lookup(word)
        if info:
            greek, roman, meaning = info
            print(f"  {word}  →  {greek}  ({roman})  '{meaning}'")

    if unknown:
        print(f"  unknown syllables: {', '.join(unknown)}")
    print()


def interactive() -> None:
    print("\n  LINEAR B TRANSLITERATOR")
    print("  Enter hyphen-separated syllables, e.g:  wa-na-ka")
    print("  Separate multiple words with spaces:    wa-na-ka te-o")
    print("  :q to quit\n")

    while True:
        try:
            text = input("  ▸ ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not text:
            continue
        if text in (":q", ":quit", "quit", "exit"):
            break

        process(text)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        process(" ".join(sys.argv[1:]))
    else:
        interactive()
