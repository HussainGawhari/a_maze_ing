import os
import time
from typing import Dict, List, Tuple
from .mazegen.generator import MazeGenerator
from .strategy.base import GenerationStrategy

from .renderer_ascii_color import render_ascii_color

ERROR = "\033[91m"
RESET = "\033[0m"
ENTRY = "\033[94m"  # синий / blue
EXIT = "\033[95m"   # фиолетовый / purple
PATH = "\033[92m"   # зелёный / green


def animate_path(grid: List[List[int]],
                 entry: Tuple[int, int],
                 exit: Tuple[int, int],
                 path: List[str],
                 pattern_coords: List[Tuple[int, int]],
                 colors: Dict[str, str],
                 delay: float = 0.1) -> None:
    """
    Animates the solution path step by step in the terminal.

    Args:
        grid: 2D maze grid containing wall bitmasks.
        entry: Starting cell coordinates (x, y).
        exit: Ending cell coordinates (x, y).
        path: List of moves ("N", "S", "E", "W").
        pattern_coords: Coordinates of special pattern cells.
        colors: Dictionary of ANSI color codes.
        delay: Time delay between animation frames in seconds.

    Returns:
        None
    """

    x, y = entry
    snake_path = []

    for move in path:
        if move == 'N':
            y -= 1
        if move == 'S':
            y += 1
        if move == 'E':
            x += 1
        if move == 'W':
            x -= 1

        snake_path.append(move)

        os.system("clear")

        render_ascii_color(
            grid=grid,
            entry=entry,
            exit=exit,
            path=snake_path,
            pattern_coords=pattern_coords,
            colors=colors,
            head=(x, y)
        )

        time.sleep(delay)


def display_maze(maze: MazeGenerator,
                 show_path: bool,
                 display_mode: str,
                 colors: Dict[str, str],
                 strategy: GenerationStrategy) -> None:
    """
    Displays the maze using different rendering modes.

    Args:
        maze: Maze instance containing grid and metadata.
        show_path: If True, display the solution path.
        display_mode: Rendering mode ("ascii", "hex", "both", "mlx").
        colors: Dictionary containing ANSI color settings.
        strategy: Generation strategy used for maze creation
            (used for mlx mode).

    Returns:
        None
    """

    grid = maze.get_grid()

    if display_mode in ("ascii", "both"):
        render_ascii_color(
            grid=grid,
            entry=maze.get_entry(),
            exit=maze.get_exit(),
            path=maze.get_solution() if show_path else [],
            pattern_coords=maze.pattern_coords,
            colors=colors
        )
    elif display_mode == "mlx":
        from src.mlx_renderer import render_mlx

        render_mlx(
            grid=grid,
            entry=maze.get_entry(),
            exit=maze.get_exit(),
            path=maze.get_solution(),
            pattern_coords=set(maze.pattern_coords),
            maze=maze,
            strategy=strategy
        )
        return
    if display_mode in ("hex", "both"):
        # печать в hex (лабиринт) / print maze in hex
        for row in grid:
            print(''.join(format(cell, 'X') for cell in row))  # Вывод hex
        print()

        # entry / exit / path
        print(f"{ENTRY}ENTRY:{RESET} {maze.get_entry()}")
        print(f"{EXIT}EXIT:{RESET} {maze.get_exit()}")
        print(f"{PATH}PATH:{RESET} {''.join(maze.get_solution())}")


def rotate_colors(colors: Dict[str, str], mode: int) -> None:
    """
    Cycles through predefined color themes for terminal rendering.

    Args:
        colors: Dictionary of ANSI color codes to modify.
        mode: Color scheme index (0, 1, or 2).

    Returns:
        None
    """

    if mode == 0:
        colors["path"] = "\033[32m"  # green
        colors["wall"] = "\033[96m"  # blue
        colors["pattern"] = "\033[35m"  # purple
        colors["entry"] = "\033[37m"  # white
        colors["exit"] = "\033[31m"  # red
    elif mode == 1:
        colors["path"] = "\033[36m"  # blue
        colors["wall"] = "\033[35m"  # purple
        colors["pattern"] = "\033[33m"  # yellow
        colors["entry"] = "\033[37m"  # white
        colors["exit"] = "\033[91m"  # red
    elif mode == 2:
        colors["path"] = "\033[32m"  # green
        colors["wall"] = "\033[30m"  # white
        colors["pattern"] = "\033[93m"  # yellow
        colors["entry"] = "\033[95m"  # purple
        colors["exit"] = "\033[95m"  # purple
