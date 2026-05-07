from .ascii_display import AsciiDisplay
from .both_display import BothDisplay
from .hex_display import HexDisplay
from .base import Display


class DisplayFactory:
    """
    Factory class for creating display strategies.

    This class instantiates the appropriate display implementation
    based on the provided mode (ascii, hex, or both).
    """

    @staticmethod
    def create(mode: str) -> Display:
        """
        Create a display strategy based on the given mode.

        Args:
            mode: Display mode ("ascii", "hex", or "both").

        Returns:
            Display: An instance of a display strategy.

        Raises:
            ValueError: If the mode is unknown
        """

        mode = mode.lower()

        if mode == "ascii":
            return AsciiDisplay()
        elif mode == "hex":
            return HexDisplay()
        elif mode == "both":
            return BothDisplay()
        else:
            raise ValueError("Unknown display mode")
