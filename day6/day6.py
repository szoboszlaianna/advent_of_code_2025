def read_problem_grid(file_name: str) -> list[list[str]]:
    """Read the grid input from the given file and return a list of token lists.

    Each line is split on whitespace so numbers and annotations (e.g. +, *) become
    their own entries: [["123","328","51","64"], ["45","64","387","23"], ...]
    """
    grid: list[list[str]] = []
    with open(file_name, "r") as file:
        for raw in file:
            stripped = raw.strip()
            if not stripped:
                continue
            tokens = stripped.split()
            grid.append(tokens)
    return grid


def read_problems(grid: list[list[str]]) -> None:
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    final_results = 0

    for c in range(cols):
        vertical = [grid[r][c] for r in range(rows)]
        print(f"Column {c} tokens: {vertical}")
        # iterate from the end
        symbol = grid[rows - 1][c]
        result = 1 if symbol == "*" else 0
        for r in range(rows - 2, -1, -1):
            result = (
                result * int(grid[r][c]) if symbol == "*" else result + int(grid[r][c])
            )
        print(f"Column {c} result: {result}")
        final_results += result
    return final_results


if __name__ == "__main__":
    grid = read_problem_grid("input.txt")
    print(grid)
    print(f"Read grid with {len(grid)} rows.")
    final_result = read_problems(grid)
    print(f"Final result: {final_result}")
