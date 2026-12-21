from models import pupils, classes, links
from queries import relations, first, second, third


if __name__ == "__main__":
    import sys
    one, many = relations(pupils, classes, links)
    variants = sys.argv[1].upper() if len(sys.argv) > 1 else "АБВГДЕ"
    for v in variants:
        if v not in "АБВГДЕ":
            raise SystemExit("Используйте букву А, Б, В, Г, Д или Е")
        print(v + "1", first(one, v))
        print(v + "2", second(pupils, classes, v))
        print(v + "3", third(many, v))
