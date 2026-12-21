import unittest
from models import Computer, DisplayClass, Access
from queries import class_computers, mean_ram, available


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.rooms = [
            DisplayClass(1, "Класс 1"),
            DisplayClass(2, "Медиакласс"),
            DisplayClass(3, "Второй класс"),
        ]
        self.pcs = [
            Computer(1, "Аист", 8, 1),
            Computer(2, "Бета", 8, 1),
            Computer(3, "Гамма", 16, 1),
            Computer(4, "Алмаз", 32, 2),
        ]

    def test_class_word(self):
        result = class_computers(self.pcs, self.rooms)
        self.assertEqual(result, {
            "Класс 1": ["Аист", "Бета", "Гамма"],
            "Второй класс": [],
        })

    def test_mean_and_order(self):
        result = mean_ram(self.pcs, self.rooms)
        self.assertEqual(result, [("Медиакласс", 32), ("Класс 1", 10.67)])

    def test_access(self):
        links = [Access(1, 1), Access(1, 3), Access(2, 1), Access(4, 2)]
        result = available(self.pcs, self.rooms, links)
        self.assertEqual(result, {
            "Аист": ["Класс 1", "Второй класс"],
            "Алмаз": ["Медиакласс"],
        })


if __name__ == "__main__":
    unittest.main()
