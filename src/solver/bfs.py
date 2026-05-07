from collections import deque

from ..mazegen.constants import NORTH, EAST, SOUTH, WEST
from ..mazegen.generator import MazeGenerator
from .base import SolverStrategy


class BFSSolver(SolverStrategy):
    """
    Breadth-First Search (BFS) maze solver.

    This solver explores the maze level by level and guarantees
    the shortest path (when all moves have equal cost).
    """

    def solve(self, maze: MazeGenerator) -> None:
        """
        Compute the shortest path in the maze using BFS and store it
        in `maze.solution`.

        Args:
            maze: Maze instance containing grid, entry and exit.

        Returns:
            None
        """

        queue = deque([maze.entry])

        visited = set()
        visited.add(maze.entry)

        parent = {}  # (x,y) -> (prev_x, prev_y, move)

        directions = [
            (0, -1, "N", NORTH, SOUTH),
            (1, 0, "E", EAST, WEST),
            (0, 1, "S", SOUTH, NORTH),
            (-1, 0, "W", WEST, EAST),
        ]

        while queue:
            x, y = queue.popleft()

            if (x, y) == maze.exit:
                break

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
                queue.append((nx, ny))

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
