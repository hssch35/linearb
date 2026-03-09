SYLLABARY = {
    "𐀀": "a",   "𐀁": "e",   "𐀂": "i",   "𐀃": "o",   "𐀄": "u",


    "𐀅": "da",  "𐀆": "de",  "𐀇": "di",  "𐀈": "do",  "𐀉": "du",

    "𐀊": "ja",  "𐀋": "je", "𐀍": "jo",


    "𐀏": "ka",  "𐀐": "ke",  "𐀑": "ki",  "𐀒": "ko",  "𐀓": "ku",


    "𐀔": "ma",  "𐀕": "me",  "𐀖": "mi",  "𐀗": "mo",  "𐀘": "mu",

    "𐀙": "na",  "𐀚": "ne",  "𐀛": "ni",  "𐀜": "no",  "𐀝": "nu",


    "𐀞": "pa",  "𐀟": "pe",  "𐀠": "pi",  "𐀡": "po",  "𐀢": "pu",


    "𐀣": "qa",  "𐀤": "qe",  "𐀥": "qi",  "𐀦": "qo",


    "𐀨": "ra",  "𐀩": "re",  "𐀪": "ri",  "𐀫": "ro",  "𐀬": "ru",

    "𐀭": "sa",  "𐀮": "se",  "𐀯": "si",  "𐀰": "so",  "𐀱": "su",


    "𐀲": "ta",  "𐀳": "te",  "𐀴": "ti",  "𐀵": "to",  "𐀶": "tu",

    "𐀷": "wa",  "𐀸": "we",  "𐀹": "wi",  "𐀺": "wo",

    "𐀼": "za",  "𐀽": "ze",  "𐀿": "zo",

    "𐁀": "a2", "𐁁": "a3", "𐁂": "au",  "𐁆": "pu2", "𐁃": "dwe", "𐁄": "dwo", "𐁇": "pte", "𐁈": "ra2", "𐁉": "ra3", "𐁊": "ro2", "𐁋": "ta2", "𐁌": "twe", 
    "𐁅": "nwa", "𐁍": "two",
}

TRANSIT_TO_GLYPH = {v: k for k, v in SYLLABARY.items()}

LOGOGRAMS = {
    "𐂀": "MAN",
    "𐂁": "WOMAN",
    "𐂃": "EQUID",
    "𐂆": "EWE",
    "𐂇": "RAM",
    "𐂈": "GOAT",
    "𐂊": "PIG",
    "𐂋": "BOAR",
    "𐂌": "COW",
    "𐂍": "BULL",
    "𐂏": "BARLEY",
    "𐂐": "OLIVE",
    "𐂑": "SPICE",
    "𐂚": "BRONZE",
    "𐂝": "WOOL",
    "𐂠": "HORN",
    "𐂷": "SWORD",
    "𐂸": "TREE",
    "𐃆": "SPEAR",
    "𐃉": "SWORD",
}

KNOWN_WORDS = {
    "wa-na-ka":     ("ϝάναξ",      "wanax",        "king / lord"),
    "ra-wa-ke-ta":  ("λαϝαγέτας",  "lawagetas",    "leader of the people / war-leader"),
    "do-e-ro":      ("δοῦλος",     "doelos",       "slave / servant"),
    "do-e-ra":      ("δούλα",      "doela",        "female slave"),
    "ko-wa":        ("κόρϝα",      "korwa",        "girl"),
    "ko-wo":        ("κόρϝος",     "korwos",       "boy"),
    "po-me":        ("ποιμήν",     "poimen",       "shepherd"),
    "a-re-ka-sa-da-ra": ("Ἀλεξάνδρα", "Aleksandra", "Alexandra (personal name)"),
    "e-ko-so":      ("ἕξ",        "hekso",        "six"),
    "pe-mo":        ("σπέρμο",    "spermo",       "seed / grain"),
    "ka-ko":        ("χαλκός",    "khalkos",      "bronze"),
    "ku-ru-so":     ("χρυσός",    "khrusos",      "gold"),
    "a-re-pa":      ("ἀλοιφή",    "aloiphe",      "ointment / oil"),
    "to-so":        ("τόσσος",    "tossos",       "so many / total"),
    "o-u-qe":       ("οὔτε",      "oute",         "and not / nor"),
    "te-o":         ("θεός",      "theos",        "god"),
    "po-ti-ni-ja":  ("πότνια",    "potnia",       "mistress / lady (divine title)"),
    "a-ta-na":      ("Ἀθάνα",     "Athana",       "Athena"),
    "e-ra":         ("Ἥρα",       "Hera",         "Hera"),
    "pa-ja-wo-ne":  ("Παιάϝων",   "Paiawon",      "Paean (Apollo)"),
    "di-wo":        ("Διϝός",     "Diwos",        "of Zeus"),
    "ti-ri-po":     ("τρίπους",   "tripous",      "tripod (cauldron)"),
    "di-pa":        ("δέπας",     "depas",        "cup / vessel"),
    "a-pi-qo-ro":   ("ἀμφίπολος", "amphipolos",  "attendant / handmaid"),
    "ke-ra-me-we":  ("κεραμεύς",  "kerameues",    "potter"),
    "ka-na-pe-u":   ("κναφεύς",   "knapheos",     "fuller (cloth worker)"),
    "to-ko-so-wo-ko": ("τοξουργός","toxourgos",   "bow-maker"),
}