import pytest
from unittest.mock import Mock
from area import area, display


def test_rectangle():
    assert area(2, 3) == 6


def test_fraction():
    assert area(0.5, 5) == 2.5


def test_invalid():
    with pytest.raises(ValueError):
        area(0, 3)


def test_display():
    output = Mock()
    display(2, 3, output)
    output.assert_called_once_with("Площадь: 6")
