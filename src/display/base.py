from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Dict

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class Display(ABC):
    """ Abstract base class for maze display strategies."""

    @abstractmethod
    def render(
        self, maze: "MazeGenerator", show_path: bool, colors: Dict[str, str]
    ) -> None:
        """
        Render the maze using a specific display strategy.

        Args:
            maze: The maze instance to display.
            show_path: Display the solution path: true/false.
            colors: Mapping of maze elements to colors.

        Returns:
            None
        """
        pass
