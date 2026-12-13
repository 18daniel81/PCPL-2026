from colorama import Fore, init
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square

N = 2

if __name__ == "__main__":
    init(autoreset=True)
    figures = [
        (Fore.BLUE, Rectangle(N, N, "синий")),
        (Fore.GREEN, Circle(N, "зелёный")),
        (Fore.RED, Square(N, "красный")),
    ]
    for ink, figure in figures:
        print(ink + repr(figure))
