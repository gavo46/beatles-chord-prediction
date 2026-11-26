from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
import json
import numpy as np

with open("data/processed/split.json") as f:
    data = json.load(f)

train = data["train"]
test = data["test"]

feature_train = []
target_train = []

for song in train:
    chords = train[song]
    for i in range(2, len(chords)):
        feature_train.append({"prev2": chords[i-2], "prev1":chords[i-1]})
        target_train.append(chords[i])

vec = DictVectorizer()
feature_train_nums = vec.fit_transform(feature_train)

model = LogisticRegression(max_iter=1000)
model.fit(feature_train_nums, target_train)

feature_test = []
target_test = [] # not used by model

for song in test:
    chords = test[song]
    for i in range(2, len(chords)):
        feature_test.append({"prev2": chords[i-2], "prev1":chords[i-1]})
        target_test.append(chords[i])

feature_test_nums = vec.transform(feature_test)

probs = model.predict_proba(feature_test_nums) 

total = 0
top_hit = 0
top3_hits = 0
for row, real in zip(probs, target_test):
    order = np.argsort(row)
    top3 = order[-3:][::-1]
    top3_chords = model.classes_[top3]
    total += 1
    if real == top3_chords[0]:
        top_hit += 1
    if real in top3_chords:
        top3_hits += 1

print(top_hit / total)
print(top3_hits / total)