import json
from collections import Counter

with open("data/processed/split.json") as f:
    data = json.load(f)

train = data["train"]
test = data["test"]

training_chords = []
for key in train:
    training_chords.extend(train[key])
    
top3 = [pair[0] for pair in Counter(training_chords).most_common(3)]

total = 0
top_hit = 0
top3_hits = 0
for key in test:
    for item in test[key][1:]:
        total += 1
        if item == top3[0]:
            top_hit += 1
        if item in top3:
            top3_hits += 1
print(top_hit/total)
print(top3_hits/total)



