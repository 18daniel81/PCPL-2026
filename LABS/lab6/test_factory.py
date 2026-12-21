from unittest.mock import patch
from factory import RectangleCreator, TriangleCreator, Triangle


def test_type():
    assert isinstance(TriangleCreator().create(2, 3), Triangle)


def test_rectangle():
    assert RectangleCreator().calculate(2, 3) == 6


def test_triangle():
    assert TriangleCreator().calculate(2, 3) == 3


def test_calls():
    creator = RectangleCreator()
    with patch.object(creator, "create") as create:
        create.return_value.area.return_value = 17
        assert creator.calculate(2, 3) == 17
        create.assert_called_once_with(2, 3)
        create.return_value.area.assert_called_once_with()
