import sqlite3


class FailingConnection:
    def __init__(self, connection, *, should_fail, error="injected"):
        self.connection = connection
        self.should_fail = should_fail
        self.error = error

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        if exc_type is not None:
            self.connection.rollback()
            return False
        self.connection.commit()
        return False

    def execute(self, sql, params=()):
        if self.should_fail(sql, params):
            raise sqlite3.OperationalError(self.error)
        return self.connection.execute(sql, params)


def repository_character(*, hit_points=10):
    return {
        "id": "char-1",
        "identity": {"name": "Aria"},
        "hit_points": {
            "current": hit_points,
            "maximum": 20,
            "temporary": 0,
        },
        "conditions": ["Blessed"],
    }


def repository_encounter(*, round_number=2):
    return {
        "id": "enc-1",
        "active": True,
        "round": round_number,
        "active_participant_id": "part-1",
        "participants": [
            {
                "id": "part-1",
                "name": "Aria",
                "side": "player",
                "initiative": 15,
                "hp_current": 10,
                "hp_max": 20,
                "character_link": True,
            }
        ],
    }
