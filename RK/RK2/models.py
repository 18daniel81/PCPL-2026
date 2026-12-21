from dataclasses import dataclass


@dataclass
class Computer:
    id: int
    name: str
    ram_gb: int
    room_id: int


@dataclass
class DisplayClass:
    id: int
    name: str


@dataclass
class Access:
    computer_id: int
    room_id: int


rooms = [
    DisplayClass(1, "Дисплейный класс 101"),
    DisplayClass(2, "Класс графики"),
    DisplayClass(3, "Лаборатория сетей"),
]
computers = [
    Computer(1, "Атлас", 8, 1),
    Computer(2, "Вектор", 16, 1),
    Computer(3, "Спектр", 16, 1),
    Computer(4, "Альфа", 32, 2),
    Computer(5, "Байт", 8, 3),
]
# Удалённый доступ из аудиторий задаётся отдельно от размещения.
links = [
    Access(1, 1), Access(1, 3), Access(2, 1),
    Access(4, 2), Access(5, 3),
]
