from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Generator

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class GenerationStrategy(ABC):
    """
    Abstract base class for maze generation strategies.
    """

    @abstractmethod
    def generate(
        self, maze: "MazeGenerator"
    ) -> Generator["MazeGenerator", None, None] | None:
        """
        Generate a maze using the implemented strategy.

        Args:
            maze: The MazeGenerator instance to modify.

        Returns:
            Generator[MazeGenerator, None, None] | None:
                A generator yielding intermediate maze states if animation
                is enabled, otherwise None for immediate generation.
        """

        ...
