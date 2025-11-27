
from textblob import TextBlob
from nrclex import NRCLex

def analyze_basic(text: str):
    blob = TextBlob(text)
    emotions = NRCLex(text).raw_emotion_scores
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    label = "positive" if polarity > 0 else "negative" if polarity < 0 else "neutral"
    return {
        "sentiment": {
            "polarity": polarity,
            "subjectivity": subjectivity,
            "label": label
        },
        "emotions": emotions
    }
