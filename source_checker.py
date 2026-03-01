import whois
from urllib.parse import urlparse
import datetime


def check_domain_age(domain):
    try:
        info = whois.whois(domain)
        creation_date = info.creation_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        age = (datetime.datetime.now() - creation_date).days / 365
        return age
    except:
        return 0


def source_score(url):

    parsed = urlparse(url)
    domain = parsed.netloc

    score = 50

    if url.startswith("https"):
        score += 10

    age = check_domain_age(domain)

    if age > 5:
        score += 20
    elif age < 1:
        score -= 20

    suspicious = [".xyz", ".click", ".top"]

    if any(tld in domain for tld in suspicious):
        score -= 20

    return max(0, min(score, 100))