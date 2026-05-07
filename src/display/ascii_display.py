from typing import TYPE_CHECKING, Dict

from src.renderer_ascii_color import render_ascii_color

from .base import Display

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class AsciiDisplay(Display):

    """
    ASCII renderer for displaying the maze in the terminal.

    This class uses colored ASCII output to visualize the maze,
    including entry, exit, walls, and optionally the solution path.
    """

    def render(
        self, maze: "MazeGenerator", show_path: bool, colors: Dict[str, str]
    ) -> None:
        """
        Render the maze in ASCII format.

        Args:
            maze: The maze instance to display.
            show_path: Display the solution path: true/false.
            colors: Mapping of elements(path, walls, etc.) to ANSI color codes.

        Returns:
            None
        """
        render_ascii_color(
            maze.get_grid(),
            entry=maze.get_entry(),
            exit=maze.get_exit(),
            path=maze.get_solution() if show_path else [],
            pattern_coords=maze.pattern_coords,
            colors=colors,
        )
