from typing import Any, Dict

from .bfs import BFSSolver
from .dfs import DFSSolver


class SolverFactory:
    """
    Factory class responsible for creating maze solver instances.
    """

    @staticmethod
    def create(config: Dict[str, Any]) -> BFSSolver | DFSSolver:
        """
        Create a solver instance based on configuration.

        Args:
            config: Configuration dictionary containing solver settings.
                Expected key:
                - "solver": type of solver ("bfs" or "dfs")

        Returns:
            BFSSolver | DFSSolver:
                An instance of the selected solver strategy.

        Raises:
            ValueError:
                If the solver type is unknown.
        """

        solver_type = config.get("solver", "bfs").lower()

        if solver_type == "bfs":
            return BFSSolver()
        elif solver_type == "dfs":
            return DFSSolver()
        else:
            raise ValueError("Unknown solver")
