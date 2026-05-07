from abc import ABC, abstractmethod


class BaseMazeGenerator(ABC):
    """ Abstract base class for maze generation strategies. """

    @abstractmethod
    def generate(self) -> None:
        """
        Generate a maze.

        This method must be implemented by concrete generation strategies.
        It is responsible for creating the maze structure.

        Returns:
            None
        """
        pass
