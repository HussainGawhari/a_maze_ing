from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..mazegen.generator import MazeGenerator


class SolverStrategy(ABC):
    """
    Abstract base class for maze-solving strategies.
    """

    @abstractmethod
    def solve(self, maze: "MazeGenerator") -> None:
        """
        Solve the given maze and store the resulting path inside it.

        Args:
            maze: The maze instance to solve.

        Returns:
            None
        """

        pass
