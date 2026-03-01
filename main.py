from scraper import extract_text_from_url
from source_checker import source_score
from claim_extractor import extract_claims
from evidence_search import search_news
from verifier import similarity_score
from ai_engine import ai_analyze
from scorer import final_score


def is_url(text):
    return text.startswith("http://") or text.startswith("https://")


def process_input(user_input):

    if is_url(user_input):
        content = extract_text_from_url(user_input)
        src_score = source_score(user_input)
    else:
        content = user_input
        src_score = 50

    claims = extract_claims(content)

    evidence_links = []
    similarity_avg = 0

    if claims:
        evidence_links = search_news(claims[0])

        if evidence_links:
            similarity_avg = 0.6   # demo placeholder

    # Final numeric score
    score = final_score(src_score, similarity_avg * 100)

    # LLM explanation using SAME score
    llm_result = ai_analyze(
        claims,
        evidence_links,
        score
    )

    return {
        "final_score": score,
        "claims": claims,
        "evidence_links": evidence_links,
        "llm_analysis": llm_result
    }