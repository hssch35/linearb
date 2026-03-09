import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from data.syllabary import SYLLABARY, TRANSIT_TO_GLYPH, LOGOGRAMS, KNOWN_WORDS

def decode_glyphs(text: str) -> str:
    """ Convert a string of Liner V glyphs to transliteration."""
    result = []
    for char in text:
        if char in SYLLABARY:
            result.append(SYLLABARY[char])
        elif char in LOGOGRAMS:
            result.append(f"[{LOGOGRAMS[char]}]")
        elif char == " ":
            result.append("-")
        else:
            result.append(char)
    return "".join(result)

def encode_transliteration(text: str) -> str:
    """Convert a hyphen-separated transliteration to Linear B glyphs."""
    syllables = text.lower().strip().split("-")
    result = []
    for syl in syllables:
        syl = syl.strip()
        if syl in TRANSIT_TO_GLYPH:
            result.append(TRANSIT_TO_GLYPH[syl])
        else:
            result.append(f"[{syl}?]")
    return "".join(result)

def lookup_word(query: str) -> dict | None:
    """Look up a Mycenaean word by its Linear B transliteration."""
    query = query.lower().strip()
    if query in KNOWN_WORDS:
        greek, roman, meaning = KNOWN_WORDS[query]
        return {
            "linear_b": query,
            "greek": greek,
            "romanised": roman,
            "meaning": meaning,
            "glyphs": encode_transliteration(query),
        }

    matches = {k: v for k, v in KNOWN_WORDS.items() if query in k}
    if matches:
        return {"partial_matches": list(matches.keys())}
    return None

def show_syllabary_table():
    """Print a nicely formatted syllabary chart."""
    vowels = ["a", "e", "i", "o", "u"]
    consonants = ["d", "j", "k", "m", "n", "p", "q", "r", "s", "t", "w", "z"]

    print("\n" + "=" * 60)
    print("LINEAR B SYLLABARY")
    print("=" * 60)
    print(f" {'':8}", end="")
    for v in vowels:
        print(f" -{v}", end="")
    print()
    print(" " + "-" * 56)

    for c in consonants:
        print(f" {c}- ", end="")
        for v in vowels:
            syl = c + v
            glyph = TRANSIT_TO_GLYPH.get(syl, "")
            print(f" {glyph} {syl}", end="")
        print()

    print("\n PURE VOWELS:")
    for v in vowels:
        glyph = TRANSIT_TO_GLYPH.get(v, "?")
        print(f"  {v}: {glyph}")
    print("=" * 60 + "\n")


def interactive_decoder():
    """Interactive loop for decoding/encoding Linear B."""
    print("\n" + "=" * 60)
    print("  ◈  LINEAR B DECODER")
    print("  Type a word to look up, or paste Linear B glyphs.")
    print(" Commands: :table :quit :list")
    print("=" * 60)

    while True:
        try:
            user_input = input("\n▸ ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n Closing decoder!")
            break

        if not user_input:
            continue

        if user_input == ":quit":
            print("Bye!")
            break

        elif user_input == ":table":
            show_syllabary_table()

        elif user_input == ":list":
            print(f"\n {len(KNOWN_WORDS)} known Mycenean words:")
            for word, (greek, roman, meaning) in sorted(KNOWN_WORDS.items()):
                print(f" {word:25} -> {greek:18} ({roman}) '{meaning}'")

        elif all(ord(c) > 127 or c == " " for c in user_input):
            decoded = decode_glyphs(user_input)
            print(f"\n Glyphs : {user_input}")
            print(f" Translit: {decoded}")

        else:
            result = lookup_word(user_input)
            if result is None:
                glyphs = encode_transliteration(user_input)
                print(f"\n Transliteration: {user_input}")
                print(f" Linear B glyphs : {glyphs}")
                print(f" (Word not in known lexicon)")
            elif "partial_matches" in result:
                print(f"\n Partial matches: {', '.join(result['partial_matches'])}")
            else:
                print(f"\n Linear B  : {result['linear_b']}")
                print(f" Greek     : {result['greek']}")
                print(f" Romanised : {result['romanised']}")
                print(f" Meaning   : {result['meaning']}")
                print(f" Glyphs    : {result['glyphs']}")
