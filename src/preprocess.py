from pathlib import Path
from parser import parse
import random, json

folder = Path("data/raw/chordlab")
files = sorted(list(folder.rglob("*.lab")))
songs = {}
for file in files:
    if "CD2_-_12_-_Revolution_9.lab" == file.name:
        continue
    chords = []
    with open(file) as f:
        for line in f:
            line_as_list = line.split()
            if len(line_as_list) < 3:
                continue
            chord_final = parse(line_as_list[2])
            if chord_final != None:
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