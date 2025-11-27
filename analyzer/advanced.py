from collections import Counter
import re
from textblob import TextBlob
from nrclex import NRCLex

# Very simple English stopword list to clean up keywords
STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "in", "on", "at", "for",
    "of", "to", "is", "are", "was", "were", "it", "this", "that", "with",
    "as", "by", "from", "be", "have", "has", "had", "do", "does", "did",
    "so", "not", "no", "yes", "i", "you", "he", "she", "they", "we",
    "my", "your", "his", "her", "their", "our", "me", "them", "us",
    "there", "here", "what", "when", "where", "why", "how", "can", "could",
    "would", "should", "will", "just", "about", "into", "over", "under",
    "again", "more", "most", "very", "also", "too", "than"
}

def extract_keywords(text: str, max_keywords: int = 10):
    """
    Simple keyword extractor:
    - lowercases text
    - tokenizes with TextBlob
    - removes stopwords
    - keeps alphabetic tokens
    - lemmatizes
    - returns top N by frequency
    """
    blob = TextBlob(text.lower())
    tokens = []

    for word in blob.words:
        w = word.lower()
        if not w.isalpha():
            continue
        if w in STOPWORDS:
            continue
        # use lemmatize() to group similar forms
        tokens.append(word.lemmatize())

    freq = Counter(tokens)
    keywords = [w for w, _ in freq.most_common(max_keywords)]
    return keywords

def classify_tone(polarity: float, subjectivity: float) -> str:
    """
    Very simple tone classifier based on sentiment scores.
    """
    if polarity > 0.35 and subjectivity < 0.5:
        return "confident"
    if polarity > 0.35 and subjectivity >= 0.5:
        return "enthusiastic"
    if polarity < -0.35 and subjectivity >= 0.4:
        return "frustrated"
    if polarity < -0.35 and subjectivity < 0.4:
        return "critical"
    if -0.15 <= polarity <= 0.15 and subjectivity < 0.4:
        return "neutral/objective"
    return "mixed"

def analyze_advanced(text: str):
    """
    Advanced analysis using only TextBlob + NRCLex:
    - overall sentiment label
    - polarity & subjectivity
    - ranked emotions
    - top keywords
    - tone classification
    - sentence-level sentiment breakdown
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0:
        overall_label = "positive"
    elif polarity < 0:
        overall_label = "negative"
    else:
        overall_label = "neutral"

    # Emotions ranked (NRCLex top_emotions gives list of (emotion, score))
    nrc = NRCLex(text)
    emotions_ranked = [
        {"emotion": emo, "score": float(score)}
        for emo, score in nrc.top_emotions
    ]

    # Keywords
    keywords = extract_keywords(text, max_keywords=10)

    # Tone
    tone = classify_tone(polarity, subjectivity)

    # Sentence-level sentiment
    sentences = []
    for sent in blob.sentences:
        s_polarity = sent.sentiment.polarity
        if s_polarity > 0:
            s_label = "positive"
        elif s_polarity < 0:
            s_label = "negative"
        else:
            s_label = "neutral"

        sentences.append({
            "text": str(sent),
            "polarity": s_polarity,
            "label": s_label
        })

    return {
        "overall_sentiment": overall_label,
        "polarity": polarity,
        "subjectivity": subjectivity,
        "emotions_ranked": emotions_ranked,
        "keywords": keywords,
        "tone": tone,
        "sentences": sentences
    }
