def read_coordinates(filename):
    coordinates = []
    with open(filename, "r") as f:
        for line in f:
            x, y, z = map(int, line.strip().split(","))
            coordinates.append((x, y, z))
    return coordinates


if __name__ == "__main__":
    coords = read_coordinates("test_input.txt")
    for coord in coords:
        print(coord)
