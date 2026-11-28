from pathlib import Path
from parser import parse, ROOTS
import random, json

def key_root(path):
    candidates = []
    if path.is_file():
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line_list = line.split()
                if len(line_list) >= 4 and line_list[2] == "Key":
                    dur = float(line_list[1]) - float(line_list[0])
                    candidates.append((dur, line_list[3]))
    longest = None
    if candidates:
        longest = max(candidates)
    key = None
    if longest != None:
        key = ROOTS[longest[1].split(":")[0]]
    return key
    

folder = Path("data/raw/chordlab")
files = sorted(list(folder.rglob("*.lab")))
songs = {}
for file in files:
    if "CD2_-_12_-_Revolution_9.lab" == file.name:
        continue
    key_path = Path(str(file).replace("chordlab", "keylab"))
    home = key_root(key_path)
    if home == None:
        continue
    chords = []
    with open(file) as f:
        for line in f:
            line_as_list = line.split()
            if len(line_as_list) < 3:
                continue
            chord_final = parse(line_as_list[2])
            if chord_final != None:
                root, group = chord_final
                transposed_root = (root - home) % 12
                chord_final = (transposed_root, group)
                chords.append(str(chord_final))
        songs[file.stem] = chords
    
names = list(songs.keys())
random.seed(0)
random.shuffle(names)
cut = int(.8 * len(names))
train_names = names[:cut]
test_names = names[cut:]
train = {item: songs[item] for item in train_names}
test = {item: songs[item] for item in test_names}
with open("data/processed/split.json", "w") as f:
    json.dump({"train": train, "test": test}, f)