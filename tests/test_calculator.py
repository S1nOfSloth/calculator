import pytest

from app import app
from calculator import calculate


@pytest.mark.parametrize("a,b,op,expected", [
    (2, 3, "+", 5), (5, 3, "-", 2), (4, 3, "*", 12), (10, 4, "/", 2.5), (2, 10, "^", 1024), (10, 3, "%", 1),
])
def test_operations(a, b, op, expected):
    assert calculate(a, b, op) == expected


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate(1, 0, "/")


def test_page():
    response = app.test_client().post("/", data={"a": "2", "b": "3", "op": "+"})
    assert "Результат: 5.0" in response.get_data(as_text=True)
