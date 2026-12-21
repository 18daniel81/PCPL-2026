def area(width, height):
    if width <= 0 or height <= 0:
        raise ValueError("Размеры должны быть положительными")
    return width * height


def display(width, height, output=print):
    output(f"Площадь: {area(width, height)}")


if __name__ == "__main__":
    display(2, 3)
