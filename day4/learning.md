# Learning Notes: Grid-Based Adjacency Problems

## Problem Type

This belongs to a family of **grid adjacency and neighborhood-based algorithms**.
This is a **grid-based adjacency-counting** problem. You iterate over each cell in a 2D grid and inspect its neighbors. A cell is considered accessible if it satisfies some rule based on the count of adjacent cells.

## What To Consider When Facing These Problems

- **Grid boundaries**: Avoid indexing outside the grid.
- **Neighbor directions**: Typically 8 directions (N, NE, E, SE, S, SW, W, NW).
- **Conditions per cell**: Only apply logic when the cell contains the relevant symbol (e.g., '@').
- **Performance**: Usually O(R*C*8), which is fine for typical grid sizes.
- **Data representation**: Store the grid as a list of strings or a 2D array.
- **Problem parallels**: Minesweeper, Game of Life, flood fill, connected components.

## Related Algorithms

- **Minesweeper neighbor counting** – count bombs around a cell.
- **Conway's Game of Life** – compute next state by looking at 8 neighbors.
- **Flood fill (BFS/DFS)** – explore connected regions in a grid.
- **Connected components (graph traversal)** – treat grid as a graph.
- **Island counting problems** – typical in interview challenges.
- **Cellular automata** – update grid based on local rules

```
for each cell (r, c):
    if grid[r][c] == '@':
        neighbors = count of adjacent cells that also contain '@'
        if neighbors < 4:
            accessible++
```
