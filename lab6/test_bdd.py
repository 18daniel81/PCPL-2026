from pytest_bdd import given, when, then, parsers, scenarios
from factory import RectangleCreator, TriangleCreator

scenarios("area.feature")


@given(parsers.parse("{kind} {a:d} на {b:d}"), target_fixture="data")
def dimensions(kind, a, b):
    return kind, a, b


@when("вычисляем площадь", target_fixture="result")
def compute(data):
    kind, a, b = data
    return (TriangleCreator() if kind == "треугольник" else RectangleCreator()).calculate(a, b)


@then(parsers.parse("результат {expected:d}"))
def check(result, expected):
    assert result == expected
