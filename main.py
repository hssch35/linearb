import sys

BANNER = """
╔══════════════════════════════════════╗
║     𐀀𐀛𐀤  LINEAR B EXPLORER         ║
╚══════════════════════════════════════╝
"""
MENU = """
    What would you like to explore?

    [1]  Syllabary Decoder
    Convert Linear B glyphs ↔ transliteration
    Look up known Mycenaean words

    [2]  Tablet Explorer
    Browse real tablets from Pylos, Knossos, Mycenae
    Search by topic, keyword, or free text

    [3]  Quick demo (run both)

    [q]  Quit

"""

def main():
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "decoder":
            from modules.decoder import interactive_decoder
            interactive_decoder()
            return
        elif mode == "explorer":
            from modules.explorer import interactive_explorer
            interactive_explorer()
            return

    print(BANNER)

    while True:
        print(MENU)
        choice = input("  ▸ ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("\n Goodbye!\n")
            break

        elif choice == "1":
            from modules.decoder import interactive_decoder
            interactive_decoder()

        elif choice == "2":
            from modules.explorer import interactive_explorer
            interactive_explorer()

        elif choice == "3":
            print("\n" + "-" * 62)
            print(" DEMO: TABLET EXPLORER")
            print("-" * 62)
            from modules.explorer import search_tablets
            religious = search_tablets(category="Religious")
            for t in religious:
                print(f"\n {t['id']} - {t['topic']}")
                print(f" {t['translation'][:80]}..." if len(t['translation']) > 80 else f" {t['translation']}")

            print("\n - end of demo -")

        else:
            print(" Please enter 1, 2, 3 or q")

if __name__ == "__main__":
    main()
