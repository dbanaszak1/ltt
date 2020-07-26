"""Polish programmer's layout: the single source for the on-screen keyboard, finger hints and exercise validation."""

FINGERS = {
    "l5": "lewy mały",
    "l4": "lewy serdeczny",
    "l3": "lewy środkowy",
    "l2": "lewy wskazujący",
    "l1": "lewy kciuk",
    "r1": "prawy kciuk",
    "r2": "prawy wskazujący",
    "r3": "prawy środkowy",
    "r4": "prawy serdeczny",
    "r5": "prawy mały",
}

# (base character, character with shift, finger)
_CHAR_ROWS = [
    [
        ("`", "~", "l5"),
        ("1", "!", "l5"),
        ("2", "@", "l4"),
        ("3", "#", "l3"),
        ("4", "$", "l2"),
        ("5", "%", "l2"),
        ("6", "^", "r2"),
        ("7", "&", "r2"),
        ("8", "*", "r3"),
        ("9", "(", "r4"),
        ("0", ")", "r5"),
        ("-", "_", "r5"),
        ("=", "+", "r5"),
    ],
    [(c, c.upper(), f) for c, f in zip("qwertyuiop", ["l5", "l4", "l3", "l2", "l2", "r2", "r2", "r3", "r4", "r5"])]
    + [("[", "{", "r5"), ("]", "}", "r5"), ("\\", "|", "r5")],
    [(c, c.upper(), f) for c, f in zip("asdfghjkl", ["l5", "l4", "l3", "l2", "l2", "r2", "r2", "r3", "r4"])]
    + [(";", ":", "r5"), ("'", '"', "r5")],
    [(c, c.upper(), f) for c, f in zip("zxcvbnm", ["l5", "l4", "l3", "l2", "l2", "r2", "r2"])]
    + [(",", "<", "r3"), (".", ">", "r4"), ("/", "?", "r5")],
]

# letter typed with the right Alt -> key it sits on
_ALT_GR = {"ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o", "ś": "s", "ź": "x", "ż": "z"}


def _char_key(base: str, shifted: str, finger: str) -> dict:
    letter = base.isalpha()
    return {
        "id": base,
        "label": base.upper() if letter else base,
        "shifted": "" if letter else shifted,
        "alt": next((alt for alt, key in _ALT_GR.items() if key == base), ""),
        "finger": finger,
        "width": 1,
    }


def _special_key(key_id: str, label: str, finger: str, width: float) -> dict:
    return {"id": key_id, "label": label, "shifted": "", "alt": "", "finger": finger, "width": width}


def _build_rows() -> list[list[dict]]:
    numbers, top, home, bottom = [[_char_key(*key) for key in row] for row in _CHAR_ROWS]
    top[-1]["width"] = 1.5
    return [
        numbers + [_special_key("backspace", "←", "r5", 2)],
        [_special_key("tab", "Tab", "l5", 1.5)] + top,
        [_special_key("caps", "Caps", "l5", 1.75)] + home + [_special_key("enter", "Enter", "r5", 2.25)],
        [_special_key("shift-left", "Shift", "l5", 2.25)] + bottom + [_special_key("shift-right", "Shift", "r5", 2.75)],
        [
            _special_key("ctrl-left", "Ctrl", "l5", 1.75),
            _special_key("alt-left", "Alt", "l1", 1.75),
            _special_key("space", "spacja", "l1", 8),
            _special_key("altgr", "Alt Gr", "r1", 1.75),
            _special_key("ctrl-right", "Ctrl", "r5", 1.75),
        ],
    ]


def _build_keymap() -> dict[str, dict]:
    """Character -> keys to press ("keys") and fingers that press them ("fingers"), main key first."""
    keymap = {" ": {"keys": ["space"], "fingers": ["l1"]}}

    def add(char: str, key: str, finger: str, shift: bool, alt_gr: bool = False):
        keys, fingers = [key], [finger]
        if shift:  # shift is always pressed by the opposite hand
            keys.append("shift-right" if finger.startswith("l") else "shift-left")
            fingers.append("r5" if finger.startswith("l") else "l5")
        if alt_gr:
            keys.append("altgr")
            fingers.append("r1")
        keymap[char] = {"keys": keys, "fingers": fingers}

    for row in _CHAR_ROWS:
        for base, shifted, finger in row:
            add(base, base, finger, shift=False)
            add(shifted, base, finger, shift=True)
    for char, base in _ALT_GR.items():
        finger = keymap[base]["fingers"][0]
        add(char, base, finger, shift=False, alt_gr=True)
        add(char.upper(), base, finger, shift=True, alt_gr=True)
    return keymap


KEYBOARD_ROWS = _build_rows()
KEYMAP = _build_keymap()
