def get_batteries_list(file_name: str) -> list[str]:
    """Return the input as a list of non-empty, stripped lines."""
    # Assume that file is in the same directory.
    with open(file_name, "r") as file:
        lines = [line.strip() for line in file.readlines()]

    return [line for line in lines if line]


def find_highest_battery(battery: str) -> int:
    """Find the highest battery capacity."""
    # find first max
    max_battery_position = 0
    # highest number can't be last digit
    for i in range(1, len(battery) - 1):
        print(battery[i])
        if battery[i] > battery[max_battery_position]:
            max_battery_position = i
    # now find second highest from right
    second_highest_position = max_battery_position + 1
    for j in range(max_battery_position + 2, len(battery)):
        if battery[j] > battery[second_highest_position]:
            second_highest_position = j
    highest_value = int(battery[max_battery_position]) * 10 + int(
        battery[second_highest_position]
    )
    print(highest_value)
    return highest_value


def sum_highest_batteries(batteries: list[str]):
    sum = 0
    for battery in batteries:
        sum += find_highest_battery(battery)
    return sum


if __name__ == "__main__":
    batteries = get_batteries_list("input.txt")
    sum = sum_highest_batteries(batteries)
    print(sum)
