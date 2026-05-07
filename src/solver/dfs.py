from ..mazegen.constants import NORTH, EAST, SOUTH, WEST
from ..mazegen.generator import MazeGenerator
from .base import SolverStrategy


class DFSSolver(SolverStrategy):
    """
    Depth-First Search (DFS) maze solver.

    This solver explores one path as deep as possible before backtracking.
    It does not guarantee the shortest path, but it is memory efficient
    compared to BFS.
    """

    def solve(self, maze: MazeGenerator) -> None:
        """
        Find a path in the maze using DFS and store it in `maze.solution`.

        Args:
            maze: Maze instance containing grid, entry and exit.

        Returns:
            None
        """

        visited = set()
        parent = {}  # (x,y) -> (prev_x, prev_y, move)

        directions = [
            (0, -1, "N", NORTH, SOUTH),
            (1, 0, "E", EAST, WEST),
            (0, 1, "S", SOUTH, NORTH),
            (-1, 0, "W", WEST, EAST),
        ]

        def dfs(x: int, y: int) -> bool:
            if (x, y) == maze.exit:
                return True

            for dx, dy, move, wall, opposite in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < maze.width and 0 <= ny < maze.height):
                    continue

                if (nx, ny) in visited:
                    continue

                if maze.grid[y][x] & wall:
                    continue
                if maze.grid[ny][nx] & opposite:
                    continue

                visited.add((nx, ny))
                parent[(nx, ny)] = ((x, y), move)

                if dfs(nx, ny):
                    return True

            return False

        visited.add(maze.entry)
        dfs(maze.entry[0], maze.entry[1])

        # reconstruct path
        maze.solution = []
        cur = maze.exit

        if cur not in parent:
            maze.solution = []
            return

        while cur != maze.entry:
            prev, move = parent[cur]
            maze.solution.append(move)
            cur = prev

        maze.solution.reverse()
