from typing import Dict, List, Optional, Tuple

RESET = "\033[0m"
BOLD = "\033[1m"

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def render_ascii_color(
    grid: List[List[int]],
    entry: Tuple[int, int],
    exit: Tuple[int, int],
    path: List[str],
    pattern_coords: List[Tuple[int, int]],
    colors: Dict[str, str],
    head: Optional[Tuple[int, int]] = None,
) -> None:
    """
    Render the maze in ASCII format with ANSI colors in the terminal.

    This function prints a colored ASCII representation of the maze.
    It supports walls, entry/exit markers, solution path visualization,
    and optional live "head" position for animation.

    The maze is drawn row by row using box-drawing logic:
        - NORTH/SOUTH walls control horizontal borders
        - EAST/WEST walls control vertical borders

    Args:
        grid: 2D grid of integers representing maze walls (bitmask format).
        entry: Starting coordinate (x, y).
        exit: Ending coordinate (x, y).
        path: List of moves ("N", "S", "E", "W") representing solution path.
        pattern_coords: Coordinates of fixed pattern cells ("42").
        colors: Dictionary of ANSI color codes for rendering.
        head: Optional current position for animation rendering.

    Returns:
        None
    """
    print("\033[H", end="", flush=True)

    WALL = colors["wall"]
    ENTRY = colors["entry"]
    EXIT = colors["exit"]
    PATH = colors["path"]
    PATTERN = colors["pattern"]

    height = len(grid)
    width = len(grid[0])

    # путь в координаты
    path_coords = set()
    if path and entry:
        x, y = entry
        path_coords.add((x, y))
        for move in path:
            if move == "N":
                y -= 1
            elif move == "S":
                y += 1
            elif move == "E":
                x += 1
            elif move == "W":
                x -= 1
            path_coords.add((x, y))

    pattern_set = set(pattern_coords)

    for y_row in range(height):

        # верхние стены
        line = ""
        for x_col in range(width):
            line += WALL + "+"
            line += "---" if grid[y_row][x_col] & NORTH else "   "
        line += WALL + "+" + RESET
        print(line)

        # клетки
        line = ""
        for x_col in range(width):

            # левая стенка
            line += WALL + "|" + RESET if grid[y_row][x_col] & WEST else " "

            # === СНАЧАЛА логика ===
            if (x_col, y_row) == entry:
                cell = " E "
                color = ENTRY
            elif (x_col, y_row) == exit:
                cell = " X "
                color = EXIT
            elif head and (x_col, y_row) == head:
                cell = " @ "
                color = PATH
            elif (x_col, y_row) in path_coords:
                cell = " * "
                color = PATH
            elif (x_col, y_row) in pattern_set:
                cell = " # "
                color = PATTERN
            else:
                cell = "   "
                color = ""

            # === потом цвет ===
            if color:
                line += color + cell + RESET
            else:
                line += cell

        # правая стенка
        line += (WALL + "|" + RESET) if (grid[y_row][-1] & EAST) else " "
        print(line)

    # нижняя граница
    line = ""
    for x_col in range(width):
        line += WALL + "+"
        line += "---" if grid[-1][x_col] & SOUTH else "   "
    line += WALL + "+" + RESET
    print(line)
