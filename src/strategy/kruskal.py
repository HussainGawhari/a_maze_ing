from ..mazegen.constants import NORTH, EAST, SOUTH, WEST
from ..mazegen.generator import MazeGenerator
from ..strategy.base import GenerationStrategy
from typing import Generator, Dict, Tuple


class KruskalStrategy(GenerationStrategy):
    """
    Kruskal maze generation algorithm.

    This strategy treats the maze as a graph and removes walls between
    cells while ensuring no cycles are created (Union-Find structure).
    """

    def __init__(self, animate: bool) -> None:
        """
        Initialize Kruskal generation strategy.

        Args:
            animate: If True, generation is yielded step-by-step.
        """

        self.animate = animate

    def generate(self, maze: MazeGenerator) -> Generator[MazeGenerator, None,
                                                         None]:
        """
        Generate a maze using Kruskal's algorithm.

        Args:
            maze: MazeGenerator instance to modify.

        Returns:
            Generator[MazeGenerator, None, None]:
                Yields intermediate states if animation is enabled,
                otherwise only the final maze state.
        """

        maze.reset()
        maze._draw_42()

        width, height = maze.width, maze.height
        rng = maze.rng

        parent: Dict[Tuple[int, int], Tuple[int, int]] = {}

        def find(p: Tuple[int, int]) -> Tuple[int, int]:
            if parent[p] != p:
                parent[p] = find(parent[p])
            return parent[p]

        def union(p: Tuple[int, int], q: Tuple[int, int]) -> None:
            rootP = find(p)
            rootQ = find(q)
            if rootP != rootQ:
                parent[rootP] = rootQ

        for y in range(height):
            for x in range(width):
                if not maze._is_blocked(x, y):
                    parent[(x, y)] = (x, y)

        walls = []
        for y in range(height):
            for x in range(width):
                if maze._is_blocked(x, y):
                    continue
                if x + 1 < width and not maze._is_blocked(x + 1, y):
                    walls.append((x, y, x + 1, y, EAST, WEST))
                if y + 1 < height and not maze._is_blocked(x, y + 1):
                    walls.append((x, y, x, y + 1, SOUTH, NORTH))

        rng.shuffle(walls)

        if not self.animate:
            for x1, y1, x2, y2, wall1, wall2 in walls:
                cell1 = (x1, y1)
                cell2 = (x2, y2)
                if find(cell1) != find(cell2):
                    maze.set_wall(x1, y1, x2, y2, wall1, False)
                    union(cell1, cell2)

            maze._fix_borders()

            if not maze.perfect:
                maze._add_loops()

            maze._remove_large_open_areas()

            return

        step = 0

        for x1, y1, x2, y2, wall1, wall2 in walls:
            cell1 = (x1, y1)
            cell2 = (x2, y2)

            if find(cell1) != find(cell2):
                maze.set_wall(x1, y1, x2, y2, wall1, False)
                union(cell1, cell2)

            # if step % 2 == 0:
            #     yield maze
                yield maze

            step += 1

        maze._fix_borders()

        if not maze.perfect:
            maze._add_loops()

        maze._remove_large_open_areas()

        yield maze
