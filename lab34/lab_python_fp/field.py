def field(items, *args):
    if not args:
        raise ValueError("Нужно хотя бы одно поле")
    for row in items:
        part = {k: row[k] for k in args if row.get(k) is not None}
        if part:
            yield part[args[0]] if len(args) == 1 else part


if __name__ == "__main__":
    data = [{"name": "Чай", "price": 0}, {"name": "Вода", "price": None}]
    print(list(field(data, "price")))
    print(list(field(data, "name", "price")))
