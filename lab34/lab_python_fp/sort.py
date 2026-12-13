if __name__ == "__main__":
    data = [4, -7, 0, 3, -2, 1]
    print(sorted(data, key=lambda x: abs(x), reverse=True))
    print(sorted(data, key=abs, reverse=True))
