# Language_Battle_Game
Language Battle is a Streamlit game where players guess or test 20 languages using an offline ML model (99.48% accuracy), online APIs for translation, and a box to test your own text without touching the score.

### Overview

**Language Battle** challenges players across game rounds while separating **offline language detection** from **online meaning/translation**:

- **Language Detection (Offline / Local):** Uses a TF-IDF character n-gram vectorizer and Multinomial Naive Bayes model to identify text locally without sending detection queries to external servers.
- **Translation / Meaning (Online):** Uses online translation APIs (Google Translate as primary, MyMemory as fallback) where meaning/context is needed.
- **Custom Sentence Sandbox:** Lets evaluators or users paste/type arbitrary text in a dedicated section without altering game scores or round state.

## Model & Dataset

- **Dataset:** `papluca/language-identification` (90,000 samples across 20 languages)
- **Feature Extraction:** TF-IDF with character n-grams (`1-3`, `max_features=100,000`)
- **Classifier:** Multinomial Naive Bayes (`alpha=0.1`)
- **Evaluation Result:** **99.48% test accuracy** (~52 errors out of 10,000 test samples, primarily Urdu and Hindi confused with Swahili on short/overlapping text)

## Key Features

- Interactive Streamlit game modes and scoreboard
- Read-only inference on user input (no online model retraining or weight updates during gameplay)
- Standalone **Detect Language** input box with styled high-contrast text area
- Clear architectural boundary between local classification and third-party translation APIs

## Project Structure

```text
language-battle/
├── app.py                 # Main Streamlit application & game UI
├── model.pkl              # Saved classifier (or pipeline artifact)
├── vectorizer.pkl         # Saved TF-IDF vectorizer (if separate from pipeline)
├── requirements.txt       # Python dependencies
└── README.md
