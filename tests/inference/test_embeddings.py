import inspect

import app.intelligence.embeddings as embeddings
from app.intelligence.embeddings import cosine_similarity


def test_cosine_similarity_preserves_vector_behavior():
    assert cosine_similarity([1.0, 0.0], [1.0, 0.0]) == 1.0
    assert cosine_similarity([1.0, 0.0], [0.0, 1.0]) == 0.0
    assert cosine_similarity([], [1.0]) == 0.0
    assert cosine_similarity([1.0], [1.0, 2.0]) == 0.0


def test_embeddings_has_no_direct_model_transport():
    source = inspect.getsource(embeddings)

    assert not hasattr(embeddings, "get_embedding")
    assert "httpx" not in source
    assert "/api/embeddings" not in source
