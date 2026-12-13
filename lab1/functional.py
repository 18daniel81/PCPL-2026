import sys
from math import sqrt, isfinite


def read_number(index, name):
    value = sys.argv[index] if index < len(sys.argv) else None
    while True:
        if value is None:
            value = input(f"Введите {name}: ")
        try:
            number = float(value)
            if isfinite(number):
                return number
        except ValueError:
            pass
        print(f"Ошибка ввода {name}. Нужно действительное число.")
        value = None


def expand(t):
    match t:
        case 0:
            return (0,)
        case n if n > 0:
            return (-sqrt(n), sqrt(n))
        case _:
            return ()


def solve(a, b, c):
    d = b * b - 4 * a * c
    match (a, b, c):
        case (0, 0, 0):
            return None
        case (0, 0, _):
            return []
        case (0, _, _):
            values = (-c / b,)
        case _ if d < 0:
            return []
        case _ if d == 0:
            values = (-b / (2 * a),)
        case _:
            values = ((-b + sqrt(d)) / (2 * a),
                      (-b - sqrt(d)) / (2 * a))
    return sorted(x for t in values for x in expand(t))


if __name__ == "__main__":
    args = [read_number(i, n) for i, n in enumerate("ABC", 1)]
    result = solve(*args)
    if result is None:
        print("Подходит любое действительное число.")
    elif result:
        print("Корни:", *(f"{x:.12g}" for x in result))
    else:
        print("Действительных корней нет.")
