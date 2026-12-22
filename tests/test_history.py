import database
from app import app


def test_history_saved():
    app.test_client().post("/", data={"a": "2", "b": "3", "op": "+"})
    assert database.latest() == ["2.0 + 3.0 = 5.0"]


def test_history_clear():
    database.add("1 + 1 = 2")
    app.test_client().post("/clear")
    assert database.latest() == []
