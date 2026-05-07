from typing import Any, Dict

from .dfs import DFSStrategy
from .prim import PrimStrategy
from .kruskal import KruskalStrategy


class StrategyFactory:
    @staticmethod
    def create_strategy(config: Dict[str, Any]) -> (
            DFSStrategy |
            PrimStrategy |
            KruskalStrategy
    ):
        """
        Create a maze generation strategy based on configuration.

        This factory selects and instantiates the appropriate maze generation
        algorithm (DFS, Prim, or Kruskal) depending on the configuration
        dictionary provided by the user or config file.

        Supported algorithms:
            - "dfs"     → Depth-First Search generation
            - "prim"    → Prim's algorithm generation
            - "kruskal" → Kruskal's algorithm generation

        Args:
            config: Configuration dictionary containing:
                - "algorithm": str, name of the algorithm
                   ("dfs", "prim", "kruskal")
                - "animate": str or bool, enables step-by-step generation

        Returns:
            An instance of a maze generation strategy.

        Raises:
            ValueError: If the algorithm name is not recognized.
        """

        algo = config.get("algorithm", "dfs").lower()

        animate = config.get("animate", "false").lower() == "true"

        if algo == "dfs":
            return DFSStrategy(animate)

        if algo == "prim":
            return PrimStrategy(animate)

        if algo == "kruskal":
            return KruskalStrategy(animate)

        raise ValueError("Unknown algorithm")
