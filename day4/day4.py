def read_grid_input(file_name: str) -> list[str]:
    """Read the grid input from the given file and return as a list of strings."""
    with open(file_name, "r") as file:
        lines = [line.strip() for line in file.readlines()]
    return [line for line in lines if line]


def get_grid_dimensions(grid: list[str]) -> tuple[int, int]:
    """Return the dimensions of the grid as (rows, columns)."""
    if not grid:
        return 0, 0
    return len(grid), len(grid[0])


def iterate_grid(grid: list[str]):
    """Generator to iterate over each cell in the grid."""
    # Example: iterate through the grid
    n_accessible_papers = 0
    rows, cols = get_grid_dimensions(grid)
    for r in range(rows):
        for c in range(cols):
            cell = grid[r][c]
            if cell == "@":
                print(f"Found a paper, need neighbour check({r},{c}) = {cell}")
                # CHECK neighbours - respect the boundaries!
                n_paper_neighbour = 0
                for drow in [-1, 0, 1]:
                    for dcolumn in [-1, 0, 1]:
                        if drow == 0 and dcolumn == 0:
                            continue
                        nr, nc = r + drow, c + dcolumn
                        if 0 <= nr < rows and 0 <= nc < cols:
                            neighbour = grid[nr][nc]
                            if neighbour == "@":
                                n_paper_neighbour += 1
                if n_paper_neighbour < 4:
                    print(f"Paper is reachable")
                    n_accessible_papers += 1
    return n_accessible_papers


if __name__ == "__main__":
    grid = read_grid_input("input.txt")
    n_accessible_paper = iterate_grid(grid)
    print(
        f"Finished processing grid. Number of accessible papers: {n_accessible_paper}"
    )
