import re

def clean_text(text):
    # Remove HTML tags
    text = re.sub(r'<[^>]*?>', '', text)

    # Remove URLs (optional, can keep if needed)
    text = re.sub(r'http[s]?://\S+', '', text)

    # Keep important punctuation (FIX)
    text = re.sub(r'[^a-zA-Z0-9.,()\-+/ ]', '', text)

    # Normalize spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()