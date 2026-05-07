from typing import TYPE_CHECKING, Dict

from .base import Display

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class HexDisplay(Display):
    """
    HEX renderer for displaying the maze in the terminal.

    This renderer prints the maze grid as hexadecimal values,
    where each cell encodes its walls using bit flags.
    """

    def render(
        self, maze: "MazeGenerator", show_path: bool, colors: Dict[str, str]
    ) -> None:
        """
        Render the maze in hexadecimal format.

        Args:
            maze: The maze instance to display.
            show_path: Unused in this renderer (kept for interface consistency)
            colors: Unused in this renderer.

        Returns:
            None
        """
        for row in maze.get_grid():
            print("".join(format(cell, "X") for cell in row))
