from pathlib import Path
from collections import Counter

folder = Path("data/raw/chordlab")
files = list(folder.rglob("*.lab"))
labels = []

for file in files:
    with open(file) as f:
        for line in f:
            line_as_list = line.split()
            if len(line_as_list) < 3:
                continue
            labels.append(line_as_list[2])

print(Counter(labels).most_common(30))
