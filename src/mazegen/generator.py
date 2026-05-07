import random
from collections import deque
from typing import List, Optional, Tuple, Union
from .constants import NORTH, EAST, SOUTH, WEST


class MazeGenerator:
    """
    A reusable maze generator class that creates perfect or imperfect mazes
    and provides solving capabilities.

    This class generates mazes using a depth-first search algorithm and can
    solve them using breadth-first search. The maze is represented as a grid
    of integers where each cell contains bit flags for walls in four
    directions.
    """

    def __init__(
        self,
        width: int,
        height: int,
        seed: Optional[Union[int, float, str, bytes, bytearray]] = None,
        perfect: bool = True,
        pattern: bool = False,
    ) -> None:
        """
        Initialize a new maze generator.

        Args:
            width / height: Width / Height of the maze
            seed: Random seed for reproducible generation
            perfect: If True, generates a perfect maze (no loops)
            pattern: If True, draws '42' pattern in the center

        Raises:
            ValueError: If maze size is smaller than 2*2

        Returns:
            None
        """

        if width < 2 or height < 2:
            raise ValueError("Maze must be at least 2x2")
        self.width = width
        self.height = height
        self.perfect = perfect
        self.seed = seed
        self.use_pattern = pattern
        self.rng = random.Random(seed)

        self.grid: List[List[int]] = [
            [NORTH | EAST | SOUTH | WEST for _ in range(width)]
            for _ in range(height)
        ]

        self.entry: Tuple[int, int] = (0, 0)
        self.exit: Tuple[int, int] = (width - 1, height - 1)
        self.solution: List[str] = []
        self.pattern_coords: List[Tuple[int, int]] = []

    def reset_grid(self) -> None:
        """
        Reset the maze to its initial state.

        Restores RNG, clears solutiobn and pattern data, and resets the grid.

        Returns:
            None
        """
        self.grid = [
            [NORTH | EAST | SOUTH | WEST for _ in range(self.width)]
            for _ in range(self.height)
        ]

    def generate(self, algorithm: str = "dfs") -> None:
        """
        Generate the maze using the specified algorithm.

        Args:
            algorithm: The algorithm to use ('dfs' is supported).

        Returns:
            None
        """
        self.reset()

        if self.use_pattern:
            self._draw_42()

        visited = [[False] * self.width for _ in range(self.height)]
        sx, sy = self.entry

        if self._is_blocked(sx, sy):
            return

        if algorithm == "dfs":
            self._dfs(sx, sy, visited)
        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")

        self._fix_borders()

        if not self.perfect:
            self._add_loops()
            self._remove_large_open_areas()

    def _dfs(self, x: int, y: int, visited: List[List[bool]]) -> None:
        """
        Depth-first search maze generation algorithm (iterative version).

        This method carves passages in the maze using a stack-based DFS.
        It randomly explores directions and backtracks when no moves are
            possible.

        Args:
            x: Starting X coordinate.
            y: Starting Y coordinate.
            visited: 2D matrix marking visited cells.

        Returns:
            None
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
            self.rng.shuffle(directions)

            moved = False

            for dx, dy, wall in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue

                if visited[ny][nx]:
                    continue

                if (nx, ny) in self.pattern_coords:
                    continue

                self.safe_set_wall(x, y, nx, ny, wall, False)

                stack.append((nx, ny))
                moved = True
                break

            if not moved:
                stack.pop()

    def _fix_borders(self) -> None:
        """Restore the outer border walls around the maze."""

        for y in range(self.height):
            self.grid[y][0] |= WEST
            self.grid[y][self.width - 1] |= EAST
        for x in range(self.width):
            self.grid[0][x] |= NORTH
            self.grid[self.height - 1][x] |= SOUTH

    def _remove_large_open_areas(self) -> None:
        """
        Scan the grid for fully open 3x3 areas and add a random internal wall
        to reduce large empty spaces in the maze.
        """
        for y in range(self.height - 2):
            for x in range(self.width - 2):
                # проверим 3x3 блок
                # Check 3x3 block
                open_cells = 0

                for dy in range(3):
                    for dx in range(3):
                        if self.grid[y + dy][x + dx] == 0:
                            open_cells += 1

                if open_cells == 9:
                    cx = x + self.rng.randint(0, 2)
                    cy = y + self.rng.randint(0, 2)

                    directions = []

                    if cx + 1 < self.width:
                        directions.append((1, 0, EAST, WEST))
                    if cy + 1 < self.height:
                        directions.append((0, 1, SOUTH, NORTH))

                    if not directions:
                        continue

                    dx, dy, wall, opposite = self.rng.choice(directions)

                    nx, ny = cx + dx, cy + dy

                    if not (0 <= nx < self.width and 0 <= ny < self.height):
                        continue

                    self.safe_set_wall(cx, cy, nx, ny, wall, True)

    def _draw_42(self) -> None:
        """ Draw a fixed '42' pattern in the center of the maze. """
        self.pattern_coords = []

        if self.width < 8 or self.height < 7:
            print("Maze too small for '42' pattern, skipping.")
            return

        pattern_width = 7
        pattern_height = 5

        start_x = (self.width - pattern_width) // 2
        start_y = (self.height - pattern_height) // 2

        coords_4 = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 0),
                    (2, 1), (2, 3), (2, 4)]
        coords_2 = [
            (4, 0),
            (5, 0),
            (6, 0),
            (6, 1),
            (6, 2),
            (5, 2),
            (4, 2),
            (4, 3),
            (4, 4),
            (5, 4),
            (6, 4),
        ]

        self.pattern_coords = []
        for dx, dy in coords_4 + coords_2:
            x, y = start_x + dx, start_y + dy
            if x >= self.width or y >= self.height:
                continue

            # закрываем текущую клетку
            # close the current cell
            self.grid[y][x] = NORTH | EAST | SOUTH | WEST
            self.pattern_coords.append((x, y))

        if self.entry in self.pattern_coords:
            raise ValueError("Entry cannot be inside the 42 pattern")

        if self.exit in self.pattern_coords:
            raise ValueError("Exit cannot be inside the 42 pattern")

    def _is_blocked(self, x: int, y: int) -> bool:
        """ Check whether a cell belongs to the blocked pattern area. """
        return (x, y) in self.pattern_coords

    def _bfs(self) -> None:
        """
        Breadth-first search algorithm used to solve the maze.

        This method explores the maze level by level starting from the entry
        and builds a parent map to reconstruct the shortest path to the exit.

        The resulting path is stored in `self.solution`.

        Returns:
            None
        """

        queue = deque([self.entry])

        visited = set()
        visited.add(self.entry)

        parent = {}

        directions = [
            (0, -1, "N", NORTH, SOUTH),
            (1, 0, "E", EAST, WEST),
            (0, 1, "S", SOUTH, NORTH),
            (-1, 0, "W", WEST, EAST),
        ]

        while queue:
            x, y = queue.popleft()

            if (x, y) == self.exit:
                break

            for dx, dy, move, wall, opposite in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue

                if (nx, ny) in visited:
                    continue

                if self.grid[y][x] & wall:
                    continue
                if self.grid[ny][nx] & opposite:
                    continue

                visited.add((nx, ny))
                parent[(nx, ny)] = ((x, y), move)
                queue.append((nx, ny))

        self.solution = []
        cur = self.exit

        if cur not in parent:
            self.solution = []
            return

        while cur != self.entry:
            prev, move = parent[cur]
            self.solution.append(move)
            cur = prev

        self.solution.reverse()

    def _add_loops(self) -> None:
        """ Remove selected walls to create loops in the maze. """
        for _ in range(self.width * self.height // 8):
            x = self.rng.randint(0, self.width - 2)
            y = self.rng.randint(0, self.height - 2)

            if (x, y) in self.pattern_coords:
                continue

            direction = self.rng.choice([(1, 0, EAST, WEST),
                                         (0, 1, SOUTH, NORTH)])

            dx, dy, wall, opposite = direction
            nx, ny = x + dx, y + dy

            if (nx, ny) in self.pattern_coords:
                continue

            self.safe_set_wall(x, y, nx, ny, wall, False)

    def set_wall(
        self, x: int, y: int, nx: int, ny: int, direction: int, value: bool
            ) -> None:
        """
        Set or remove a wall between two adjacent cells.

        Args:
            x: Current cell X coordinate.
            y: Current cell Y coordinate.
            nx: Neighbor cell X coordinate.
            ny: Neighbor cell Y coordinate.
            direction: Direction bitmask.
            value: True to add wall, False to remove.

        Returns:
            None
        """

        opposite = {NORTH: SOUTH, SOUTH: NORTH, EAST: WEST,
                    WEST: EAST}[direction]

        if value:
            self.grid[y][x] |= direction
            self.grid[ny][nx] |= opposite
        else:
            self.grid[y][x] &= ~direction
            self.grid[ny][nx] &= ~opposite

    def safe_set_wall(
        self, x: int, y: int, nx: int, ny: int, direction: int, value: bool
    ) -> None:

        if (x, y) in self.pattern_coords or (nx, ny) in self.pattern_coords:
            return

        self.set_wall(x, y, nx, ny, direction, value)

    def check_consistency(self) -> None:
        """
        Validate the internal consistency of the maze grid.

        This method checks that wall connections between adjacent cells
        are symmetric (EAST matches WEST, NORTH matches SOUTH).

        If inconsistencies are found, error messages are printed.

        Returns:
            None
        """

        for y in range(self.height):
            for x in range(self.width):
                if x + 1 < self.width:
                    if bool(self.grid[y][x] & EAST) != bool(self.grid[y][x + 1]
                                                            & WEST):
                        print("ERROR EAST/WEST", x, y)

                if y + 1 < self.height:
                    if bool(self.grid[y][x] & SOUTH) != bool(
                        self.grid[y + 1][x] & NORTH
                    ):
                        print("ERROR SOUTH/NORTH", x, y)

    def reset(self) -> None:
        """ Reset the generator state and restore the initial maze. """
        self.rng = random.Random(self.seed)
        self.reset_grid()
        self.solution = []
        self.pattern_coords = []

    def save_to_file(self, filename: str) -> None:
        """
        Save the maze to a file in text format.

        Format includes:
            - grid represantation in hex
            - entry coordinates
            - exit coordinates
            - solution path

        Args:
            filename: Output file path.

        Returns:
            None
        """

        with open(filename, "w") as f:
            for row in self.grid:
                f.write("".join(format(cell, "X") for cell in row) + "\n")

            f.write("\n")
            f.write(f"{self.entry[0]},{self.entry[1]}\n")
            f.write(f"{self.exit[0]},{self.exit[1]}\n")
            f.write("".join(self.solution) + "\n")

        # print("saving maze:", self.rng.random())

    def get_grid(self) -> List[List[int]]:
        """
        Return the maze grid.

        Returns:
            2D grid of wall bitmasks.
        """

        return self.grid

    def get_entry(self) -> Tuple[int, int]:
        """
        Return entry point of the maze.

        Returns:
            (x, y) entry coordinates.
        """

        return self.entry

    def get_exit(self) -> Tuple[int, int]:
        """
        Return exit point of the maze.

        Returns:
            (x, y) exit coordinates.
        """

        return self.exit

    def get_solution(self) -> List[str]:
        """
        Return the computed solution path.

        Returns:
            List of moves ('N', 'E', 'S', 'W') representing the maze solution.
        """
        self._bfs()
        return self.solution

    def set_entry(self, x: int, y: int) -> None:
        """
        Set the entry point.

        Args:
            x: X coordinate
            y: Y coordinate
        """
        self.entry = (x, y)

    def set_exit(self, x: int, y: int) -> None:
        """
        Set the exit point.

        Args:
            x: X coordinate
            y: Y coordinate
        """
        self.exit = (x, y)

    def solve(self) -> List[str]:
        """
        Solve the maze using BFS.

        Returns:
            List of moves ('N', 'E', 'S', 'W') from entry to exit.
        """
        self._bfs()
        return self.solution
