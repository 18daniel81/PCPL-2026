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


if __name__ == "__main__":
    # Е1. Компьютеры по классам
    by_room = {
        room.name: [pc.name for pc in computers if pc.room_id == room.id]
        for room in rooms if "класс" in room.name.casefold().split()
    }

    # Е2. Средний объём ОЗУ, ГБ
    averages = []
    for room in rooms:
        sizes = [pc.ram_gb for pc in computers if pc.room_id == room.id]
        if sizes:
            averages.append((room.name, round(sum(sizes) / len(sizes), 2)))
    by_ram = sorted(averages, key=lambda row: row[1], reverse=True)

    # Е3. Доступ к компьютерам на А
    names = {room.id: room.name for room in rooms}
    by_name = {
        pc.name: [names[x.room_id] for x in links if x.computer_id == pc.id]
        for pc in computers if pc.name.upper().startswith("А")
    }

    for title, rows in [
        ("Е1. Компьютеры по классам", by_room.items()),
        ("Е2. Средний объём ОЗУ, ГБ", by_ram),
        ("Е3. Доступ к компьютерам на А", by_name.items()),
    ]:
        print(title)
        for name, value in rows:
            result = ", ".join(value) if isinstance(value, list) else f"{value:.2f}"
            print(f"  {name} — {result}")
