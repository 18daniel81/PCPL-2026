from dataclasses import dataclass


@dataclass
class Pupil:
    id: int
    surname: str
    points: int
    class_id: int


@dataclass
class SchoolClass:
    id: int
    name: str


@dataclass
class Enrollment:
    pupil_id: int
    class_id: int


classes = [
    SchoolClass(1, "Академический класс"),
    SchoolClass(2, "Лицейская группа"),
    SchoolClass(3, "Инженерный класс"),
]
pupils = [
    Pupil(1, "Соколов", 80, 1),
    Pupil(2, "Андреев", 91, 2),
    Pupil(3, "Белова", 85, 1),
    Pupil(4, "Антонов", 90, 3),
]
# Школьник может посещать занятия и в другом классе.
links = [
    Enrollment(1, 1), Enrollment(1, 3),
    Enrollment(2, 2), Enrollment(3, 1), Enrollment(4, 3),
]
