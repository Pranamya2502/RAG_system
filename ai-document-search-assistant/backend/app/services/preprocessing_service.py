import re

import spacy
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nlp = spacy.load("en_core_web_sm")

STOP_WORDS = set(stopwords.words("english"))


class PreprocessingService:
    @staticmethod
    def preprocess(text: str) -> str:
        text = text.lower()

        text = re.sub(r"[^a-zA-Z\s]", " ", text)

        tokens = word_tokenize(text)

        tokens = [
            token
            for token in tokens
            if token not in STOP_WORDS
        ]

        doc = nlp(" ".join(tokens))

        processed_tokens = [
            token.lemma_
            for token in doc
            if token.is_alpha
        ]

        return " ".join(processed_tokens)
