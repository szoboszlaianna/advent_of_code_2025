def read_ranges_and_available(
    file_name: str,
) -> tuple[list[tuple[int, int]], list[int]]:
    """Read a file where the first section is ranges (a-b per line), a blank line, then available IDs.

    Returns (ranges, available) where ranges is a list of (start,end) ints and available is a list of ints.
    """
    with open(file_name, "r") as f:
        raw = f.read().splitlines()

    # split on the first blank line
    try:
        sep = raw.index("")
        range_lines = raw[:sep]
        avail_lines = raw[sep + 1 :]
    except ValueError:
        # no blank line: assume all are ranges and available is empty
        range_lines = raw
        avail_lines = []

    ranges: list[tuple[int, int]] = []
    for line in range_lines:
        if not line.strip():
            continue
        parts = line.split("-")
        if len(parts) != 2:
            raise ValueError(f"invalid range line: {line!r}")
        start, end = int(parts[0]), int(parts[1])
        ranges.append((start, end))

    available = [int(x) for x in avail_lines if x.strip()]

    return ranges, available


def check_inclusivity(
    ranges: list[tuple[int, int]], available: list[int]
) -> dict[int, bool]:
    """Check for each available ID whether it falls within any of the ranges.

    Returns a dict mapping available ID to True/False.
    """
    result: dict[int, bool] = {}
    for avail_id in available:
        in_any_range = any(start <= avail_id <= end for (start, end) in ranges)
        result[avail_id] = in_any_range
    return result


if __name__ == "__main__":
    ranges, avilable_ingredients = read_ranges_and_available("input.txt")
    print(f"Read {len(ranges)} ranges and {len(avilable_ingredients)} available IDs.")
    result = check_inclusivity(ranges, avilable_ingredients)
    count_fresh = 0
    for avail_id, is_in_range in result.items():
        status = "in range" if is_in_range else "not in range"
        print(f"Available ID {avail_id} is {status}.")
        if is_in_range:
            count_fresh += 1
    print(f"Total available IDs in range: {count_fresh}.")
