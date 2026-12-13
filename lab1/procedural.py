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


def solve(a, b, c):
    # Замена t = x²
    if a == 0:
        if b == 0:
            return None if c == 0 else []
        values = [-c / b]
    else:
        d = b * b - 4 * a * c
        if d < 0:
            return []
        if d == 0:
            values = [-b / (2 * a)]
        else:
            values = [(-b + sqrt(d)) / (2 * a),
                      (-b - sqrt(d)) / (2 * a)]
    roots = []
    for t in values:
        if t > 0:
            roots.extend([-sqrt(t), sqrt(t)])
        elif t == 0:
            roots.append(0)
    return sorted(roots)


if __name__ == "__main__":
    args = [read_number(i, n) for i, n in enumerate("ABC", 1)]
    result = solve(*args)
    if result is None:
        print("Подходит любое действительное число.")
    elif result:
        print("Корни:", *(f"{x:.12g}" for x in result))
    else:
        print("Действительных корней нет.")
