from ..mazegen.constants import NORTH, EAST, SOUTH, WEST
from ..mazegen.generator import MazeGenerator
from ..strategy.base import GenerationStrategy
from typing import Generator


class PrimStrategy(GenerationStrategy):
    def __init__(self, animate: bool) -> None:
        self.animate = animate

    def generate(self, maze: MazeGenerator) -> Generator[MazeGenerator, None,
                                                         None]:
        """
        Generate a maze using Prim's algorithm.

        Prim's algorithm grows the maze from a starting cell by randomly
        selecting walls from a frontier list and carving passages when
        connecting unvisited cells.

        This produces a more "organic" maze with many short branches.

        Args:
            maze: The maze instance to generate.

        Returns:
            A generator yielding intermediate maze states if animation is
            enabled, otherwise yields the final maze once.
        """

        maze.reset()
        maze._draw_42()

        width, height = maze.width, maze.height
        rng = maze.rng

        start_x, start_y = maze.entry

        if maze._is_blocked(start_x, start_y):
            raise ValueError("Entry inside pattern 42")

        visited = set()
        visited.add((start_x, start_y))

        walls = []

        def add(x: int, y: int) -> None:
            for dx, dy, wall, opposite in [
                (0, -1, NORTH, SOUTH),
                (1, 0, EAST, WEST),
                (0, 1, SOUTH, NORTH),
                (-1, 0, WEST, EAST),
            ]:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < width and 0 <= ny < height):
                    continue

                if (x, y) in maze.pattern_coords:
                    continue
                if (nx, ny) in maze.pattern_coords:
                    continue

                walls.append((x, y, nx, ny, wall, opposite))

        add(start_x, start_y)

        if not self.animate:
            while walls:
                i = rng.randint(0, len(walls) - 1)
                x, y, nx, ny, wall, opposite = walls.pop(i)

                if (nx, ny) in visited:
                    continue

                maze.set_wall(x, y, nx, ny, wall, False)

                visited.add((nx, ny))
                add(nx, ny)

            maze._fix_borders()

            if not maze.perfect:
                maze._add_loops()

            maze._remove_large_open_areas()

            return

        while walls:
            i = rng.randint(0, len(walls) - 1)
            x, y, nx, ny, wall, opposite = walls.pop(i)

            if (nx, ny) in visited:
                continue

            maze.set_wall(x, y, nx, ny, wall, False)

            visited.add((nx, ny))
            add(nx, ny)

            yield maze

        maze._fix_borders()

        if not maze.perfect:
            maze._add_loops()

        maze._remove_large_open_areas()

        yield maze
