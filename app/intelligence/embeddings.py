import math


def cosine_similarity(v1: list[float], v2: list[float]) -> float:
    """Pure Python cosine similarity (matches C# pgvector <=> operator behavior)."""
    if not v1 or not v2 or len(v1) != len(v2):
        return 0.0
    if not all(math.isfinite(value) for value in v1 + v2):
        return 0.0

    dot_product = sum(a * b for a, b in zip(v1, v2, strict=False))
    magnitude1 = math.sqrt(sum(a * a for a in v1))
    magnitude2 = math.sqrt(sum(b * b for b in v2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0

    return dot_product / (magnitude1 * magnitude2)
