from typing import Dict, Tuple, Optional


def parse_config(path: str) -> Dict[str, str]:
    """
    Parse a configuration file into a dictionary.

    The file must contain lines in the format:
        key=value

    Lines starting with '#' and empty lines are ignored.

    Keys are normalized to lowercase and whitespace is stripped.

    Args:
        path: Path to the configuration file.

    Returns:
        A dictionary containing configuration key-value pairs.

    Raises:
        ValueError: If a line has invalid syntax or empty key/value.
    """
    config: Dict[str, str] = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if '=' not in line:
                raise ValueError(f"Bad config syntax: '{line}' (missing '=')")
            key, value = line.split('=', 1)
            key = key.strip().lower()
            value = value.strip()
            if not key or not value:
                raise ValueError(
                    f"Bad config syntax: '{line}' (empty key/value)"
                )
            config[key] = value
    return config


def parse_optional_int(value: str) -> Optional[int]:
    """
    Convert a string to an integer or None.

    The string "none" (case-insensitive) is interpreted as None.

    Args:
        value: Input string to convert.

    Returns:
        Integer value if conversion is possible, otherwise None.
    """
    if value.lower() == "none":
        return None
    return int(value)


def validate_config(config: Dict[str, str]) -> Tuple[
    int, int, Tuple[int, int], Tuple[int, int], Optional[int]
        ]:
    """ Validate and extract configuration parameters. """
    # ---------- REQUIRED KEYS ----------
    required = ["width", "height", "entry", "exit", "output_file", "perfect"]
    for key in required:
        if key not in config:
            raise ValueError(f"{key.upper()} is required")

    # ---------- WIDTH / HEIGHT ----------
    try:
        width = int(config["width"])
        height = int(config["height"])
    except ValueError:
        raise ValueError("WIDTH and HEIGHT must be integers")

    if width < 2 or height < 2:
        raise ValueError("Maze must be at least 2x2")

    # ---------- ENTRY / EXIT ----------
    try:
        entry = tuple(map(int, config["entry"].split(",")))
        exit_ = tuple(map(int, config["exit"].split(",")))
    except ValueError:
        raise ValueError("ENTRY and EXIT must be in format x,y")

    if len(entry) != 2 or len(exit_) != 2:
        raise ValueError("ENTRY and EXIT must contain exactly 2 numbers")

    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        raise ValueError("ENTRY out of bounds")
    if not (0 <= exit_[0] < width and 0 <= exit_[1] < height):
        raise ValueError("EXIT out of bounds")
    if entry == exit_:
        raise ValueError("ENTRY and EXIT cannot be the same")

    # ---------- OUTPUT FILE ----------
    output_file = config["output_file"]
    if not output_file.endswith(".txt"):
        raise ValueError("OUTPUT_FILE must be a .txt file")

    # ---------- PERFECT ----------
    perfect_str = config["perfect"].lower()
    if perfect_str not in ("true", "false"):
        raise ValueError("PERFECT must be true or false")
    perfect = perfect_str == "true"  # noqa: F841

    # ---------- OPTIONAL: SEED ----------
    seed: Optional[int] = None
    seed_val = config.get("seed")
    if seed_val is not None:
        if isinstance(seed_val, str):
            seed = None if seed_val.lower() == "none" else int(seed_val)
        elif isinstance(seed_val, int):
            seed = seed_val
        else:
            seed = int(seed_val)

    # ---------- OPTIONAL: DISPLAY ----------
    display = config.get("display", "ascii").lower()
    if display not in ("ascii", "hex", "both", "mlx"):
        raise ValueError("DISPLAY must be ascii, hex, both or mlx")

    # ---------- OPTIONAL: ALGORITHM ----------
    algo = config.get("algorithm", "dfs").lower()
    if algo not in ("dfs", "prim", "kruskal"):
        raise ValueError("ALGORITHM must be dfs, prim or kruskal")

    # ---------- OPTIONAL: SOLVER ----------
    solver = config.get("solver", "bfs").lower()
    if solver not in ("bfs", "dfs"):
        raise ValueError("SOLVER must be bfs or dfs")

    # ---------- OPTIONAL: BOOLEAN FLAGS ----------
    for key in ["show_path", "animate"]:
        if key in config:
            val = config[key].lower()
            if val not in ("true", "false"):
                raise ValueError(f"{key.upper()} must be true or false")

    # ---------- OPTIONAL: DELAY ----------
    try:
        delay = float(config.get("delay", 0.1))
        if delay < 0:
            raise ValueError
    except ValueError:
        raise ValueError("DELAY must be a positive float")

    return width, height, entry, exit_, seed
