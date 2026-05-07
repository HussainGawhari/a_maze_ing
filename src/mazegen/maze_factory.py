from typing import Dict, Tuple, cast, Any

from .generator import MazeGenerator


class MazeFactory:
    """
    Factory responsible for creating and configuring MazeGenerator instances
    from a configuration dictionary.
    """

    @staticmethod
    def create(config: Dict[str, Any]) -> MazeGenerator:
        """
        Create and initialize a MazeGenerator from a configuration dict.

        Args:
        config :
            - width: maze width (default: 20)
            - height: maze height (default: 20)
            - perfect: is the maze perfect? ("true"/"false")
            - seed: random seed or "None"
            - entry: entry coordinates as "x,y"
            - exit: exit coordinates as "x,y"

        Returns:
            MazeGenerator
                Fully initialized maze instance with entry and exit set.
        """
        width = int(config.get("width", 20))
        height = int(config.get("height", 20))
        perfect = config.get("perfect", "true").lower() == "true"

        seed_str = config.get("seed", "None")

        if isinstance(seed_str, int):
            seed = seed_str
        elif seed_str is None:
            seed = None
        elif isinstance(seed_str, str):
            seed = None if seed_str.lower() == "none" else int(seed_str)
        else:
            seed = int(seed_str)

        maze = MazeGenerator(width, height, seed, perfect)

        entry = cast(Tuple[int, int], tuple(map(int,
                                                config["entry"].split(","))))
        exit_ = cast(Tuple[int, int], tuple(map(int,
                                                config["exit"].split(","))))

        maze.entry = entry
        maze.exit = exit_

        return maze
