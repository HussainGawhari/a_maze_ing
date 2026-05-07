from typing import TYPE_CHECKING, Dict

from .ascii_display import AsciiDisplay
from .base import Display
from .hex_display import HexDisplay

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class BothDisplay(Display):
    """Combined renderer for displaying the maze
    in both ASCII and HEX formats."""

    def render(
        self, maze: "MazeGenerator", show_path: bool, colors: Dict[str, str]
    ) -> None:
        """
        Render the maze using both ASCII and HEX displays.

        Args:
            maze: The maze instance to display.
            show_path: Display the solution path: true/false (used by ASCII)
            colors: Color configuration for ASCII rendering

        Returns:
            None
        """
        AsciiDisplay().render(maze, show_path, colors)
        HexDisplay().render(maze, show_path, colors)
