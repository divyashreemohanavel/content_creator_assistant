import re
import html
from langdetect import detect

def clean_text(text):
    text = html.unescape(text)
    text = re.sub(r'<.*?>', '', text)
    return text.lower()

def filter_english_comments(comments):
    english_comments = []

    for c in comments:
        try:
            lang = detect(c)

            if lang == "en":
                english_comments.append(c)

        except:
            continue

    return english_comments