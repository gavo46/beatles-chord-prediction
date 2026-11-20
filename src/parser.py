ROOTS = {
    "C": 0,  "B#": 0,
    "C#": 1, "Db": 1,
    "D": 2,
    "D#": 3, "Eb": 3,
    "E": 4,  "Fb": 4,
    "F": 5,  "E#": 5,
    "F#": 6, "Gb": 6,
    "G": 7,
    "G#": 8, "Ab": 8,
    "A": 9,
    "A#": 10, "Bb": 10,
    "B": 11, "Cb": 11,
}

DOMINANT = ["7", "9", "11", "13"]

MAJOR = ["maj", "maj7", "maj9", "maj11", "maj13"]

MINOR = ["min", "min7", "min9", "min11", "min13"]

MISC = ["dim", "aug", "hdim7", "dim7", "sus4", "sus2", "5", "1"]

def parse(item):
    if item == 'N' or item == 'X':
        return None
    tone = item.split("/")[0].split("(")[0].split(":")[0]
    chord_type = item.split("/")[0].split("(")[0]
    if ":" in item:
        chord_type = chord_type.split(":")[1]
    else:
        chord_type = "maj"
    group = None
    if chord_type in MAJOR:
        group = "major"
    elif chord_type in DOMINANT:
        group = "dominant"
    elif chord_type in MINOR:
        group = "minor"
    else:
        group = "misc"
    return (ROOTS[tone], group)

