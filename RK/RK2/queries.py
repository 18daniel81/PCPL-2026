def class_computers(computers, rooms):
    by_room = {
        room.name: [pc.name for pc in computers if pc.room_id == room.id]
        for room in rooms if "класс" in room.name.casefold().split()
    }
    return by_room


def mean_ram(computers, rooms):
    averages = []
    for room in rooms:
        sizes = [pc.ram_gb for pc in computers if pc.room_id == room.id]
        if sizes:
            averages.append((room.name, round(sum(sizes) / len(sizes), 2)))
    by_ram = sorted(averages, key=lambda row: row[1], reverse=True)
    return by_ram


def available(computers, rooms, links):
    names = {room.id: room.name for room in rooms}
    by_name = {
        pc.name: [names[x.room_id] for x in links if x.computer_id == pc.id]
        for pc in computers if pc.name.upper().startswith("А")
    }
    return by_name
