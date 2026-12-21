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


names = {c.id: c.name for c in classes}
people = {p.id: p.surname for p in pupils}
one = [(p.surname, names[p.class_id]) for p in pupils]
many = [(people[e.pupil_id], names[e.class_id]) for e in links]


def grouped(rows, by_prefix):
    return {c: [s for s, name in rows if name == c]
            for _, c in rows if (c.startswith("А") if by_prefix
                                 else "класс" in c.lower().split())}


def first(rows, variant):
    if variant == "А":
        return sorted(rows, key=lambda pair: pair[1])
    if variant == "Б":
        return sorted(rows)
    if variant == "В":
        return [(s, c) for s, c in rows if s.startswith("А")]
    if variant == "Д":
        return [(s, c) for s, c in rows if s.endswith("ов")]
    return grouped(rows, variant == "Г")


def second(pupils, classes, variant):
    functions = {
        "А": sum, "Б": len, "В": min, "Г": max,
        "Д": lambda xs: sum(xs) / len(xs),
        "Е": lambda xs: round(sum(xs) / len(xs), 2),
    }
    result = []
    for c in classes:
        xs = [p.points for p in pupils if p.class_id == c.id]
        if xs or variant in "АБ":
            result.append((c.name, functions[variant](xs)))
    return sorted(result, key=lambda pair: pair[1], reverse=True)


def third(rows, variant):
    if variant in "АД":
        return grouped(rows, variant == "Д")
    if variant == "В":
        return sorted(rows)
    if variant == "Г":
        return sorted(rows, key=lambda pair: pair[1])
    return {s: [c for name, c in rows if name == s]
            for s, _ in rows if (s.endswith("ов") if variant == "Б"
                                  else s.startswith("А"))}


if __name__ == "__main__":
    import sys
    variants = sys.argv[1].upper() if len(sys.argv) > 1 else "АБВГДЕ"
    for v in variants:
        if v not in "АБВГДЕ":
            raise SystemExit("Используйте букву А, Б, В, Г, Д или Е")
        print(v + "1", first(one, v))
        print(v + "2", second(pupils, classes, v))
        print(v + "3", third(many, v))
