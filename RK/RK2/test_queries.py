import unittest
from models import SchoolClass, Pupil, Enrollment
from queries import relations, first, second, third


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.classes = [SchoolClass(1, "Б класс"), SchoolClass(2, "А класс")]
        self.pupils = [Pupil(1, "Алов", 3, 1), Pupil(2, "Белов", 8, 2),
                       Pupil(3, "Исаева", 7, 1)]
        links = [Enrollment(1, 1), Enrollment(1, 2), Enrollment(2, 2)]
        self.one, self.many = relations(self.pupils, self.classes, links)

    def test_primary(self):
        self.assertEqual(first(self.one, "А")[0], ("Белов", "А класс"))
        self.assertEqual(first(self.one, "В"), [("Алов", "Б класс")])
        self.assertEqual(first(self.one, "Г"), {"А класс": ["Белов"]})
        self.assertEqual(first(self.one, "Б"), sorted(self.one))
        self.assertEqual(first(self.one, "Д"), self.one[:2])
        self.assertEqual(first(self.one, "Е")["Б класс"], ["Алов", "Исаева"])

    def test_points(self):
        for v, expected in zip("АБВГДЕ", [10, 2, 3, 7, 5, 5]):
            rows = second(self.pupils, self.classes, v)
            self.assertEqual(dict(rows)["Б класс"], expected)
            self.assertGreaterEqual(rows[0][1], rows[1][1])
        self.pupils.append(Pupil(4, "Ким", 1, 1))
        self.assertEqual(dict(second(self.pupils, self.classes, "Е"))["Б класс"],
                         3.67)

    def test_extra_classes(self):
        both = ["Б класс", "А класс"]
        self.assertEqual(third(self.many, "Е"), {"Алов": both})
        self.assertEqual(third(self.many, "Б")["Алов"], both)
        self.assertEqual(third(self.many, "В"), sorted(self.many))
        self.assertEqual(third(self.many, "Г")[-1], ("Алов", "Б класс"))
        self.assertEqual(third(self.many, "А")["Б класс"], ["Алов"])
        self.assertEqual(third(self.many, "Д"), {"А класс": ["Алов", "Белов"]})


if __name__ == "__main__":
    unittest.main()
