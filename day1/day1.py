# Left is deducting
# Right is adding
# 99 is followed by 0

STARTING_POINT = 50
TURNING_POINT = 100


def get_rotation_list(file_name: str) -> list[str]:
    """Return the input as a list of non-empty, stripped lines."""
    # Assume that file is in the same directory.
    with open(file_name, "r") as file:
        lines = [line.strip() for line in file.readlines()]

    return [line for line in lines if line]


def apply_instructions(instructions: list[str]) -> int:
    """Apply the rotation instructions and return how many times zero has been selected."""
    position = STARTING_POINT
    zero_counter = 0

    for instruction in instructions:
        amount = int(instruction[1:])
        delta = amount if instruction[0] == "R" else -amount

        position = (position + delta) % TURNING_POINT
        print(f"New position is {position}")
        if position == 0:
            print("Position is 0 adding 1 to counter.")
            zero_counter += 1

    return zero_counter


def _count_zero_hits(start: int, delta: int, modulus: int) -> int:
    """Count how many times position 0 is encountered while moving from start by delta steps."""
    if delta == 0:
        return 0

    s = start % modulus
    d = abs(delta)

    print(f"Counting zero hits from {start} with delta {delta} mod {modulus}")

    # first step k >= 1 that reaches 0
    if delta > 0:
        k = (modulus - s) % modulus
    else:
        k = s % modulus

    if k == 0:
        k = modulus

    if d < k:
        return 0

    print(f"From {start} moving {delta}, first 0 at step {k}, total steps {d}")
    return 1 + (d - k) // modulus


def apply_instructions_with_new_method(instructions: list[str]) -> int:
    """Apply the rotation instructions and return how many times zero has been selected or passed."""
    position = STARTING_POINT
    zero_counter = 0

    for instruction in instructions:
        amount = int(instruction[1:])
        delta = amount if instruction[0] == "R" else -int(instruction[1:])
        zero_counter += _count_zero_hits(position, delta, TURNING_POINT)
        position = (position + delta) % TURNING_POINT
        print(f"New position is {position}")

    return zero_counter


if __name__ == "__main__":
    result = get_rotation_list("input.txt")
    print(f"Applying {len(result)} steps.")
    # code = apply_instructions(result)
    # print(f"Final code is {code}.")
    new_code = apply_instructions_with_new_method(result)
    print(f"Final code with new method is {new_code}.")
