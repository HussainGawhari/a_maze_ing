import tkinter as tk
from tkinter import Button, messagebox
import time
# import os
import sys
from typing import List, Tuple, Set, Any

CELL_SIZE = 25

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8


def render_mlx(
        grid: List[List[int]],
        entry: Tuple[int, int],
        exit: Tuple[int, int],
        path: List[str],
        pattern_coords: Set[Tuple[int, int]],
        maze: Any,
        strategy: Any) -> None:
    """
    Launch a Tkinter graphical interface to render and interact with the maze.

    This function creates a full graphical window using Tkinter where the maze
    is displayed. It supports:
        - Real-time rendering of the maze grid
        - Player movement using "w", "a", "s", "d"
        - Path visualization
        - Solution animation
        - Maze regeneration using a generation strategy
        - Color theme switching
        - Timer tracking

    The function also integrates maze generation and solving pipelines,
    and updates the GUI dynamically during generation when using an
    animated strategy.

    Args:
        grid: 2D list representing the maze structure (bitmask walls).
        entry: Starting coordinate (x, y).
        exit: Ending coordinate (x, y).
        path: Solution path as a list of moves ("N", "S", "E", "W").
        pattern_coords: Set of coordinates belonging to fixed patterns
            ("42" shape that cannot be modified).
        maze: MazeGenerator instance containing full maze state.
        strategy: Maze generation strategy instance (DFS, Prim, Kruskal).

    Returns:
        None
    """

    height = len(grid)
    width = len(grid[0])

    win = tk.Tk()
    win.title("A-Maze-ing")

    after_id = None

    def close_window() -> None:
        """Close the window and cancel pending scheduled callbacks.
        Закрыть окно и отменить все запланированные отложенные вызовы."""

        if after_id is not None:
            try:
                win.after_cancel(after_id)
            except tk.TclError:
                pass
        win.destroy()
        sys.exit(0)

    win.protocol("WM_DELETE_WINDOW", close_window)

    canvas = tk.Canvas(
        win,
        width=width * CELL_SIZE,
        height=height * CELL_SIZE,
        bg="black"
    )
    canvas.pack()

    canvas.focus_set()

    start_time = time.time()

    timer_label = tk.Label(
        win,
        text="Time: 0s",
        font=("Comic Relief", 14, 'bold'),
        bg="#323B55",
        fg="#C7CCDB"
    )
    timer_label.pack()

    player_x, player_y = entry
    anim_x, anim_y = entry
    anim_index = 0
    animating = False
    is_generating = True
    btn_new_game = None

    solution_coords = set()
    solution_active = False
    game_over = False
    color_mode = 0
    player_path: List[Tuple[int, int]] = []
    timer_running = False

    colors = [
        {
            "bg": "#CDCDCD",
            "entry": "#68475C",
            "exit": "#573A43",
            "pattern": "#654560",
            "solution": "#8F6593",
            "visited": "#AEA4BF",
            "player": "#654560",
            "player_anim": "#3B252C"
        },
        {
            "bg": "#D6EFBB",
            "entry": "#3D7068",
            "exit": "#42755E",
            "pattern": "#598C91",
            "solution": "#88C2CA",
            "visited": "#9ECE9A",
            "player": "#064248",
            "player_anim": "#EBEBAF"
        },
        {
            "bg": "#C7CCDB",
            "entry": "#363F5A",
            "exit": "#5E576E",
            "pattern": "#5E5760",
            "solution": "#E1E5EE",
            "visited": "#767B91",
            "player": "#50576E",
            "player_anim": "#F7C59F"
        },
        {
            "bg": "#BCAD71",
            "entry": "#4F493B",
            "exit": "#58452E",
            "pattern": "#583E23",
            "solution": "#93885E",
            "visited": "#66532F",
            "player": "#E9E6FF",
            "player_anim": "#583E23"
        },
        {
            "bg": "#D0FFE9",
            "entry": "#74444E",
            "exit": "#74444E",
            "pattern": "#AEA4BF",
            "solution": "#B9CCC3",
            "visited": "#B4B8C1",
            "player": "#C4F4C7",
            "player_anim": "#9087A0"
        },
    ]

    pattern_set = set(pattern_coords)

    def set_generating(state: bool) -> None:
        """Enable or disable UI actions during maze generation.
        Включить или отключить действия интерфейса во время
        генерации лабиринта."""
        nonlocal is_generating

        is_generating = state

        if btn_new_game is None:
            return

        if state:
            btn_new_game.config(state="disabled", text="Generating...")
        else:
            btn_new_game.config(state="normal", text="New Game")

    def update_timer() -> None:
        """Update the elapsed time displayed in the interface."""
        nonlocal after_id

        if game_over or not timer_running:
            return

        if not win.winfo_exists():
            return

        elapsed = int(time.time() - start_time)
        timer_label.config(text=f"Time: {elapsed}s")
        after_id = win.after(1000, update_timer)

    def draw() -> None:
        """Redraw the maze, player, and current visual overlays."""
        canvas.delete("all")

        for y in range(height):
            for x in range(width):
                x1 = x * CELL_SIZE
                y1 = y * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                c = colors[color_mode]

                if (x, y) == entry:
                    color = c["entry"]
                elif (x, y) == exit:
                    color = c["exit"]
                elif (x, y) in pattern_set:
                    color = c["pattern"]
                elif solution_active and (x, y) in solution_coords:
                    color = c["solution"]
                elif (x, y) in player_path:
                    color = c["visited"]
                else:
                    color = c["bg"]

                canvas.create_rectangle(x1, y1, x2, y2, fill=color,
                                        outline="")

                cell = grid[y][x]

                if cell & 1:  # NORTH
                    canvas.create_line(x1, y1, x2, y1, fill="black", width=3)
                if cell & 2:  # EAST
                    canvas.create_line(x2, y1, x2, y2, fill="black", width=3)
                if cell & 4:  # SOUTH
                    canvas.create_line(x1, y2, x2, y2, fill="black", width=3)
                if cell & 8:  # WEST
                    canvas.create_line(x1, y1, x1, y2, fill="black", width=3)

    def move(dx: int, dy: int, wall: int) -> None:
        """Move the player if no wall blocks the chosen direction."""
        nonlocal player_x, player_y
        nonlocal game_over

        if is_generating:
            return

        c = colors[color_mode]

        cell = grid[player_y][player_x]

        if cell & wall:
            return

        player_x += dx
        player_y += dy

        pos = (player_x, player_y)

        if pos in player_path:
            idx = player_path.index(pos)
            del player_path[idx+1:]
        else:
            player_path.append(pos)

        draw()

        canvas.create_oval(
            player_x * CELL_SIZE + 6,
            player_y * CELL_SIZE + 6,
            (player_x + 1) * CELL_SIZE - 6,
            (player_y + 1) * CELL_SIZE - 6,
            fill=c["player_anim"]
        )

        if (player_x, player_y) == exit:
            print("🎉 YOU WIN!!!")
            game_over = True

            elapsed = int(time.time() - start_time)

            messagebox.showinfo(
                "Victory 🎉",
                f"You win in {elapsed} seconds!"
            )

    def animate_step() -> None:
        """Animate the next step of the solution path."""
        nonlocal anim_index, anim_x, anim_y, animating
        c = colors[color_mode]

        if not animating:
            return

        if anim_index >= len(path):
            animating = False
            return

        move = path[anim_index]

        if move == 'N':
            anim_y -= 1
        elif move == 'S':
            anim_y += 1
        elif move == 'W':
            anim_x -= 1
        elif move == 'E':
            anim_x += 1

        anim_index += 1

        draw()

        canvas.create_oval(
            anim_x * CELL_SIZE + 6,
            anim_y * CELL_SIZE + 6,
            (anim_x + 1) * CELL_SIZE - 6,
            (anim_y + 1) * CELL_SIZE - 6,
            fill=c["player_anim"]
        )

        if anim_index >= len(path):
            animating = False
            return

        win.after(80, animate_step)

    win.bind("<w>", lambda e: move(0, -1, NORTH))
    win.bind("<s>", lambda e: move(0, 1, SOUTH))
    win.bind("<a>", lambda e: move(-1, 0, WEST))
    win.bind("<d>", lambda e: move(1, 0, EAST))

    def build_solution() -> Set[Tuple[int, int]]:
        """Build the set of coordinates belonging to the solution path."""
        x, y = entry
        coords = set()
        coords.add((x, y))

        for move in path:
            if move == 'N':
                y -= 1
            elif move == 'S':
                y += 1
            elif move == 'W':
                x -= 1
            elif move == 'E':
                x += 1
            coords.add((x, y))

        return coords

    def aff_solution() -> None:
        """Toggle solution display and launch its animation."""
        nonlocal solution_active
        nonlocal solution_coords
        nonlocal anim_index, anim_x, anim_y, animating

        if is_generating:
            return

        solution_active = not solution_active

        if solution_active:
            solution_coords = build_solution()

            anim_index = 0
            anim_x, anim_y = entry
            animating = True

            animate_step()

        else:
            animating = False
            solution_coords = set()

        draw()

    def start_timer() -> None:
        nonlocal start_time, timer_running
        timer_running = True
        start_time = time.time()
        update_timer()

    def animate_generation(gen: Any) -> None:
        nonlocal grid
        try:
            next(gen)
            grid = maze.get_grid()
            draw()
            win.after(20, lambda: animate_generation(gen))
        except StopIteration:
            from src.solver.solver_factory import SolverFactory
            solver = SolverFactory.create({})
            solver.solve(maze)

            update_after_generation()

    def update_after_generation() -> None:
        nonlocal grid, path, entry, exit, pattern_coords
        nonlocal is_generating

        is_generating = False

        grid = maze.get_grid()
        path = maze.get_solution()
        entry = maze.get_entry()
        exit = maze.get_exit()
        pattern_coords = maze.pattern_coords

        reset_state()
        draw()

        start_timer()
        maze.save_to_file("maze.txt")
        set_generating(False)

    def regenerate() -> None:
        nonlocal path
        nonlocal player_path, solution_coords, after_id
        nonlocal animating, anim_index, solution_active
        nonlocal game_over, timer_running

        game_over = False
        timer_running = False
        timer_label.config(text="Generating...")

        if after_id is not None:
            win.after_cancel(after_id)
            after_id = None

        set_generating(True)
        maze.reset()

        timer_label.config(text="Generating...")

        path = []
        solution_coords = set()
        player_path = [entry]

        solution_active = False
        animating = False
        anim_index = 0

        draw()

        try:
            gen = strategy.generate(maze)

            if gen is not None:
                animate_generation(gen)
            else:
                update_after_generation()

        except Exception as e:
            print("Generation error:", e)

    def reset_state() -> None:
        nonlocal player_x, player_y, player_path, solution_coords
        nonlocal animating, anim_index

        player_x, player_y = entry
        player_path = [entry]
        solution_coords = set()
        animating = False
        anim_index = 0

        draw()

    def change_colors() -> None:
        nonlocal color_mode
        color_mode = (color_mode + 1) % len(colors)

        draw()

    win.bind("<Escape>", lambda e: close_window())

    buttons_frame = tk.Frame(win)
    buttons_frame.pack(fill='x')

    Button(buttons_frame,
           text='Path',
           command=aff_solution,
           font=("Comic Relief", 16, 'bold'),
           bg='#323B55',
           activebackground='#767B91',
           activeforeground='#E1E5EE',
           fg="#C7CCDB").grid(row=0, column=0, sticky="ew")
    btn_new_game = Button(buttons_frame,
                          text='New Game',
                          command=regenerate,
                          font=("Comic Relief", 16, 'bold'),
                          bg='#323B55',
                          activebackground='#767B91',
                          activeforeground='#E1E5EE',
                          fg="#C7CCDB")
    btn_new_game.grid(row=1, column=0, sticky="ew")
    Button(buttons_frame,
           text='Color',
           command=change_colors,
           font=("Comic Relief", 16, 'bold'),
           bg='#323B55',
           activebackground='#767B91',
           activeforeground='#E1E5EE',
           fg="#C7CCDB").grid(row=2, column=0, sticky="ew")
    Button(buttons_frame,
           text='Quit',
           command=close_window,
           font=("Comic Relief", 16, 'bold'),
           bg='#323B55',
           activebackground='#767B91',
           activeforeground='#E1E5EE',
           fg="#C7CCDB").grid(row=3, column=0, sticky="ew")

    buttons_frame.columnconfigure(0, weight=1)

    try:
        maze.reset_grid()
        set_generating(True)

        timer_label.config(text="Generating...")

        gen = strategy.generate(maze)

        if gen is not None:
            animate_generation(gen)
        else:
            update_after_generation()

    except Exception as e:
        print("Generation error:", e)

    win.mainloop()
