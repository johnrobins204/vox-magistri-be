from app.services.recap_retrieval import retrieve_recap_turns


def _turn(text):
    return [{"content": text}, {"content": "x" * 200}]


TURNS = [_turn("ferryman password"), *(_turn(f"street {i}") for i in range(8))]


def _embed(text):
    return [1.0, 0.0] if "ferryman" in text else [0.0, 1.0]


def test_relevant_old_turn_is_kept_in_story_order():
    chosen = retrieve_recap_turns(TURNS, "ask the ferryman", 600, _embed)
    assert chosen[0] == TURNS[0]
    assert chosen[-1] == TURNS[-1]


def test_embedding_failure_keeps_all_turns():
    def broken(_text):
        raise RuntimeError("offline")

    assert retrieve_recap_turns(TURNS, "a new question", 600, broken) == TURNS
