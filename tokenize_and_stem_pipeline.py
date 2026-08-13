import sqlite3
from nltk.stem import PorterStemmer
import string
from nltk.corpus import stopwords
import nltk
from nltk.corpus import stopwords

try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))


stemmer = PorterStemmer()
punc_table = str.maketrans("", "", string.punctuation)
markup_language = ["thumb", "thumbnail", "right", "left", "thumb",]

def tokenize_text(text):
    if not text or not text.strip():
        return []

    text = text.replace("|", " ")
    words = text.split()
    valid_tokens = []

    for word in words:
        word = word.lower().translate(punc_table)

        if not word:
            continue
        if word in stop_words or word.endswith("px"):
            continue

        stemmed_word = stemmer.stem(word)
        valid_tokens.append(stemmed_word)
        

    return valid_tokens