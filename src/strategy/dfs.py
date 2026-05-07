from ..mazegen.generator import MazeGenerator
from ..mazegen.constants import NORTH, EAST, SOUTH, WEST
from ..strategy.base import GenerationStrategy
from typing import Generator, List


class DFSStrategy(GenerationStrategy):
    """
    Depth-First Search (DFS) maze generation strategy.

    This strategy carves passages by exploring paths deeply before
        backtracking.
    It can run in animated mode (step-by-step) or in fast mode
        (instant generation).
    """

    def __init__(self, animate: bool):
        """
        Initialize DFS generation strategy.

        Args:
            animate: If True, generation is yielded step-by-step for animation.
        """

        self.animate = animate

    def generate(self, maze: MazeGenerator) -> Generator[MazeGenerator, None,
                                                         None]:
        """
        Generate a maze using DFS algorithm.

        Args:
            maze: The MazeGenerator instance to modify.

        Returns:
            Generator[MazeGenerator, None, None]:
                Yields intermediate maze states if animation is enabled,
                otherwise yields only the final maze state.
        """

        maze.reset()
        maze._draw_42()

        visited = [[False] * maze.width for _ in range(maze.height)]
        sx, sy = maze.entry

        if maze._is_blocked(sx, sy):
            return

        if self.animate:
            yield from self._dfs_anim(maze, sx, sy, visited)
        else:
            self._dfs_fast(maze, sx, sy, visited)

        maze._fix_borders()

        if not maze.perfect:
            maze._add_loops()

        maze._remove_large_open_areas()

        yield maze

    def _dfs_fast(self, maze: MazeGenerator, x: int, y: int,
                  visited: List[List[bool]]) -> None:
        """
        Non-animated DFS maze generation.

        Args:
            maze: Maze instance.
            x: Start x coordinate.
            y: Start y coordinate.
            visited: 2D grid tracking visited cells.

        Returns:
            None
        """

        stack = [(x, y)]

        while stack:
            x, y = stack[-1]

            visited[y][x] = True

            directions = [
                (0, -1, NORTH),
                (1, 0, EAST),
                (0, 1, SOUTH),
                (-1, 0, WEST),
            ]
            maze.rng.shuffle(directions)

            moved = False

            for dx, dy, wall in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < maze.width and 0 <= ny < maze.height):
                    continue
                if visited[ny][nx]:
                    continue
                if (nx, ny) in maze.pattern_coords:
                    continue

                maze.safe_set_wall(x, y, nx, ny, wall, False)

                stack.append((nx, ny))
                moved = True
                break

            if not moved:
                stack.pop()

    def _dfs_anim(self, maze: MazeGenerator, x: int, y: int,
                  visited: List[List[bool]]) -> Generator[MazeGenerator, None,
                                                          None]:
        """
        Animated DFS maze generation.

        Args:
            maze: Maze instance.
            x: Start x coordinate.
            y: Start y coordinate.
            visited: 2D grid tracking visited cells.

        Returns:
            Generator[MazeGenerator, None, None]:
                Yields maze states at each generation step.
        """

        stack = [(x, y)]

        directions_template = [
            (0, -1, NORTH),
            (1, 0, EAST),
            (0, 1, SOUTH),
            (-1, 0, WEST),
        ]

        while stack:
            x, y = stack[-1]

            visited[y][x] = True

            directions = directions_template[:]
            maze.rng.shuffle(directions)

            moved = False

            for dx, dy, wall in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < maze.width and 0 <= ny < maze.height):
                    continue
                if visited[ny][nx]:
                    continue
                if (nx, ny) in maze.pattern_coords:
                    continue

                maze.safe_set_wall(x, y, nx, ny, wall, False)

                stack.append((nx, ny))
                moved = True

                yield maze

                break

            if not moved:
                stack.pop()
