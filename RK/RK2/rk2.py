from models import computers, rooms, links
from queries import class_computers, mean_ram, available


if __name__ == "__main__":
    by_room = class_computers(computers, rooms)
    by_ram = mean_ram(computers, rooms)
    by_name = available(computers, rooms, links)

    for title, rows in [
        ("Е1. Компьютеры по классам", by_room.items()),
        ("Е2. Средний объём ОЗУ, ГБ", by_ram),
        ("Е3. Доступ к компьютерам на А", by_name.items()),
    ]:
        print(title)
        for name, value in rows:
            result = ", ".join(value) if isinstance(value, list) else f"{value:.2f}"
            print(f"  {name} — {result}")
