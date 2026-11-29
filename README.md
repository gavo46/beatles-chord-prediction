# beatles-chord-prediction
*began as an extra-credit optional project for Stanford's CS221*

This model will be presented with a series of chords and return the best possible chord to follow it based on the rule of "intuitive but interesting". We are currently having this model learn on Beatles chord progressions which we feel fit the mold of the constraint well. 

Link: https://github.com/gavo46/beatles-chord-prediction 

# Results:
| Model | Top-1 Accuracy | Top-3 Accuracy |
|---|---|---|
| Baseline (no transposition) | 8.3% | 31.1% |
| Baseline (transposed) | 20.9% | 42.6% |
| Logistic regression (no transposition) | 27.0% | 45.9% |
| Logistic regression (transposed) | 32.4% | 56.5% |

# Sources
http://isophonics.net/content/reference-annotations-beatle
Download: http://isophonics.net/files/annotations/The%20Beatles%20Annotations.tar.gz

# Setup and Running
Run these commands to set it up:
   cd data/raw
    curl -L -o beatles.tar.gz "http://isophonics.net/files/annotations/The%20Beatles%20Annotations.tar.gz"
    tar -xzf beatles.tar.gz

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

    python3 src/preprocess.py    
    python3 src/baseline.py      
    python3 src/classifier.py   

# File Desc.
-parser.py - This takes the raw data and assigns it a key and bucket per chord.
-preprocess.py - This transposes and splits pieces of data to use in the training and testing buckets randomly.
-baseline.py - Assigns the baselines without any of the classifier logic.
-classifier.py - Logistic regression model.
-label_inventory.py - This was an auxiliary file to find the most common chords and data associated with them.

