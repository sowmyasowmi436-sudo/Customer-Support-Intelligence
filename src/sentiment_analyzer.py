
import re

POSITIVE_WORDS = {
    "happy", "good", "great", "excellent", "amazing",
    "helpful", "perfect", "resolved", "thankful",
    "satisfied", "wonderful", "fast", "love", "appreciate"
}

NEGATIVE_WORDS = {
    "bad", "worst", "poor", "angry", "upset",
    "frustrated", "disappointed", "failed", "failure",
    "broken", "issue", "problem", "error", "delay",
    "late", "refund", "unhappy", "terrible", "annoying"
}

POSITIVE_PHRASES = {
    "thank you", "works perfectly", "very helpful",
    "highly satisfied", "great service", "well done",
    "quick response", "problem solved"
}

NEGATIVE_PHRASES = {
    "not working", "very disappointed", "poor service",
    "worst experience", "not satisfied", "very unhappy",
    "waste of time", "still not working",
    "never received", "charged twice"
}

NEGATIONS = {
    "not", "no", "never", "hardly", "isn't",
    "wasn't", "don't", "doesn't", "didn't", "cannot"
}

INTENSIFIERS = {
    "very", "extremely", "really", "so", "too",
    "highly", "completely"
}


def analyze_sentiment(message):

    if not isinstance(message, str) or not message.strip():
        return {
            "sentiment": "Neutral",
            "score": 0,
            "confidence": 0
        }

    text = message.lower()
    words = re.findall(r"\b[\w']+\b", text)

    score = 0

    # Phrase detection
    for phrase in POSITIVE_PHRASES:
        if phrase in text:
            score += 2

    for phrase in NEGATIVE_PHRASES:
        if phrase in text:
            score -= 2

    # Word-level detection
    for index, word in enumerate(words):

        if word in POSITIVE_WORDS:
            value = 1

            previous_words = words[max(0, index - 2):index]

            if any(w in NEGATIONS for w in previous_words):
                value *= -1

            if any(w in INTENSIFIERS for w in previous_words):
                value *= 1.5

            score += value

        elif word in NEGATIVE_WORDS:
            value = -1

            previous_words = words[max(0, index - 2):index]

            if any(w in NEGATIONS for w in previous_words):
                value *= -1

            if any(w in INTENSIFIERS for w in previous_words):
                value *= 1.5

            score += value

    # Determine sentiment
    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    # Rule-based strength indicator, not calibrated probability
    confidence = min(95, round(abs(score) * 15 + 50)) if score != 0 else 50

    return {
        "sentiment": sentiment,
        "score": round(score, 2),
        "confidence": confidence
    }


# Quick local test
if __name__ == "__main__":

    test_messages = [
        "Thank you, the service was excellent!",
        "I am very disappointed with this poor service.",
        "My account is working.",
        "The application is not working.",
        "I am happy with the quick response."
    ]

    for message in test_messages:
        result = analyze_sentiment(message)

        print("\nMessage:", message)
        print("Sentiment:", result["sentiment"])
        print("Score:", result["score"])
        print("Confidence indicator:", result["confidence"])
