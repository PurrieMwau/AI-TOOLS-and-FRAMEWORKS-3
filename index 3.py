import spacy
from textblob import TextBlob

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Sample Amazon reviews
reviews = [
    "I love my new Apple iPhone 13! The camera is amazing.",
    "This Samsung TV is overpriced and the picture quality is poor.",
    "The Sony headphones are comfortable and sound great.",
    "Terrible experience with the Dell laptop. It keeps crashing.",
    "My new Nike running shoes are super comfy and stylish!"
]

# Process each review
for review in reviews:
    doc = nlp(review)
    
    # Extract named entities
    entities = [(ent.text, ent.label_) for ent in doc.ents if ent.label_ in ["PRODUCT", "ORG"]]
    
    # Rule-based sentiment using TextBlob
    sentiment = TextBlob(review).sentiment.polarity
    sentiment_label = "Positive" if sentiment > 0 else "Negative" if sentiment < 0 else "Neutral"
    
    # Output
    print(f"Review: {review}")
    print(f"Entities: {entities}")
    print(f"Sentiment: {sentiment_label}\n")


# OUTPUT EXAMPLE
Review: I love my new Apple iPhone 13! The camera is amazing.
Entities: [('Apple', 'ORG')]
Sentiment: Positive

Review: This Samsung TV is overpriced and the picture quality is poor.
Entities: [('Samsung', 'ORG')]
Sentiment: Negative
