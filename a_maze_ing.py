import os
import sys
import time

from src.mazegen.maze_factory import MazeFactory
from src.strategy.strategy_factory import StrategyFactory
from src.solver.solver_factory import SolverFactory
from src.config_parser import parse_config, validate_config
from src.ui import display_maze, animate_path, rotate_colors

ERROR = "\033[91m"
RESET = "\033[0m"


def a_maze_ing() -> None:
    print("\033c", end="")
    print("\033[?25l", end="")
    try:
        if len(sys.argv) != 2:
            print("Usage: python a_maze_ing.py config.txt")
            return

        colors = {
            "wall": "\033[90m",
            "entry": "\033[94m",
            "exit": "\033[95m",
            "path": "\033[92m",
            "pattern": "\033[93m",
        }

        config = parse_config(sys.argv[1])

        width, height, entry_coords, exit_coords, seed = validate_config(
            config
            )

        show_path = config.get("show_path", "true").lower() == "true"
        animate = config.get("animate", "false").lower() == "true"
        delay = float(config.get("delay", 0.1))
        display_mode = config.get("display", "ascii").lower()
        color_mode = 0

        # ---------------- MAZE ----------------
        maze = MazeFactory.create({
            **config,
            "width": width,
            "height": height,
            "seed": seed,
        })

        maze.set_entry(*entry_coords)
        maze.set_exit(*exit_coords)

        strategy = StrategyFactory.create_strategy(config)

        # ================== INITIAL GENERATION ==================
        gen = strategy.generate(maze)

        if animate and display_mode == "ascii":
            for _ in gen:
                os.system("clear")
                display_maze(
                    maze,
                    show_path=False,
                    display_mode="ascii",
                    colors=colors,
                    strategy=strategy
                )
                time.sleep(delay)
        else:
            for _ in gen:
                pass

        solver = SolverFactory.create(config)
        solver.solve(maze)
        maze.save_to_file(config["output_file"])

        # ================== UI LOOP ==================
        while True:
            os.system("clear")

            if animate and show_path and display_mode == "ascii":
                animate_path(
                    maze.get_grid(),
                    maze.get_entry(),
                    maze.get_exit(),
                    maze.get_solution(),
                    maze.pattern_coords,
                    colors,
                    delay,
                )
            else:
                display_maze(maze, show_path, display_mode, colors, strategy)

            print("\n=== A-Maze-ing ===\n")
            print("1. Re-generate maze")
            print("2. Toggle path")
            print("3. Rotate colors")
            print("4. Quit")

            print("\033[?25h", end="")
            choice = input("Choice? ").strip()
            print("\033[F\033[K", end="")
            print("\033[?25l", end="")

            if choice == "1":
                maze.reset()

                strategy = StrategyFactory.create_strategy(config)
                gen = strategy.generate(maze)

                if animate and display_mode == "ascii":
                    for _ in gen:
                        os.system("clear")
                        display_maze(
                            maze,
                            show_path=False,
                            display_mode="ascii",
                            colors=colors,
                            strategy=strategy
                        )
                        time.sleep(delay)
                else:
                    for _ in gen:
                        pass

                solver.solve(maze)

                maze.get_solution()

                maze.save_to_file(config["output_file"])

            elif choice == "2":
                show_path = not show_path

            elif choice == "3":
                rotate_colors(colors, color_mode)
                color_mode = (color_mode + 1) % 3

            elif choice == "4":
                print("\033[?25h", end="")
                sys.exit(0)

            else:
                print("Invalid choice")
                time.sleep(1)

    except FileNotFoundError:
        print(f"{ERROR}❌ Config file not found{RESET}")

    except ValueError as e:
        print(f"{ERROR}❌ {e}{RESET}")

    except Exception as e:
        print(f"{ERROR}❌ Unexpected error: {e}{RESET}")
        import traceback
        traceback.print_exc()

    finally:
        print("\033[?25h", end="")


if __name__ == "__main__":
    a_maze_ing()
