def get_id_list(file_name: str) -> list[str]:
    """Return the input as a list of non-empty, stripped ranges.
    Accept comma-separated or newline-separated ranges."""
    with open(file_name, "r") as file:
        content = file.read()
    parts = [part.strip() for part in content.replace("\n", ",").split(",")]
    return [p for p in parts if p]


def get_id_range(id_range: str) -> tuple[str, str]:
    """Return the starting ID and the number of IDs to consider from the range string."""
    start_str, end_str = id_range.split("-")
    return int(start_str), int(end_str)


def is_invalid_id(id_number: int) -> bool:
    """Return True if the numeric ID has an even number of digits and both halves are identical."""
    s = str(id_number)
    if len(s) % 2 != 0:
        return False
    half = len(s) // 2
    return s[:half] == s[half:]


def is_invalid_id_part2(id_number: int) -> bool:
    """Return True if the numeric ID is invalid: has at least twice digits repeated."""
    s = str(id_number)
    # possible chunk lengths
    for k in range(1, len(s) // 2 + 1):
        if len(s) % k != 0:
            continue
        # check for repeated chunks
        else:
            for i in range(0, len(s), k):
                chunk = s[i : i + k]
                repetitions = len(s) // k
                if chunk * repetitions == s:
                    return True


def sum_invalid_ids(id_range: tuple[int, int], is_invalid_id=is_invalid_id) -> int:
    """Sum all invalid IDs in the inclusive range using is_invalid_id to test each ID."""
    invalid_ids_sum = 0
    for id_number in range(id_range[0], id_range[1] + 1):
        if is_invalid_id(id_number):
            print(f"ID {id_number} is invalid (repeated halves).")
            invalid_ids_sum += id_number
    return invalid_ids_sum


if __name__ == "__main__":
    id_ranges = get_id_list("input.txt")
    invalid_sum = 0
    for id_range in id_ranges:
        print(f"Processing ID range {id_range}")
        start, end = get_id_range(id_range)
        invalid_sum += sum_invalid_ids((start, end), is_invalid_id_part2)
    print(f"Total sum of invalid IDs: {invalid_sum}")
