import nltk
nltk.download('punkt')

from nltk.tokenize import sent_tokenize

nltk.download("punkt")


def extract_claims(text):

    sentences = sent_tokenize(text)

    claims = [s for s in sentences if len(s) > 40]

    return claims[:5]