import re

_SPLIT = re.compile(
    r"[\s.,;:!?()\[\]{}\"'\u201c\u201d\u2018\u2019\u0964\u0965|/\\\-\u2013\u2014_*\u2022\u2026<>=+#@&%$^~`]+"
)


def tokenize(text: str) -> list[str]:
    """Lowercase and split on whitespace and punctuation.

    Do not use the regex word class: it splits Devanagari words at vowel signs.
    """
    return [t for t in _SPLIT.split(text.lower()) if t]


def char_ngrams(text: str, n: int = 4) -> list[str]:
    """Character n-grams per token; short tokens stay whole. Helps inflected languages."""
    grams: list[str] = []
    for token in tokenize(text):
        if len(token) <= n:
            grams.append(token)
        else:
            grams.extend(token[i : i + n] for i in range(len(token) - n + 1))
    return grams


def rrf_fuse(rankings: list[list[dict]], k: int = 60, top_n: int = 10) -> list[dict]:
    """Reciprocal Rank Fusion: score = sum over lists of 1 / (k + rank)."""
    scores: dict[str, float] = {}
    docs: dict[str, dict] = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking, start=1):
            cid = hit["chunk_id"]
            scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
            docs.setdefault(cid, hit)
    ordered = sorted(scores, key=scores.get, reverse=True)[:top_n]
    return [{**docs[c], "score": scores[c]} for c in ordered]