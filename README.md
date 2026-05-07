*This project has been created as part of the 42 curriculum by hgawhari, acherpak*

# A-Maze-ing


## 💡 DESCRIPTION

This project implements a complete maze generation and solving system in Python.
The goal is to create a reusable module that can generate mazes of different sizes.

At its core, the project provides a `MazeGenerator` class capable of generating grid-based mazes of customizable size. The generation is based on a Depth-First Search (DFS) algorithm with backtracking, which ensures a structured and logical exploration of the grid. This approach produces coherent mazes and guarantees connectivity between cells.

The generator supports both:

        🎯 **perfect mazes** (with a single unique solution)
        🎯 **imperfect mazes** (with additional loops), allowing more complex and varied structures

This project implements three classic maze generation algorithms: Depth-First Search (DFS), Prim’s Algorithm, and Kruskal’s Algorithm. Each produces a perfect maze (a maze without loops and with a single path between any two cells) when configured accordingly, but they differ in style and behavior.

An additional feature of this project is the integration of a fixed “42” pattern embedded inside the maze. This pattern is preserved during generation and acts as a constraint, making the generation process more interesting and technically challenging. If the maze is too small to contain the "42" pattern, an error message is displayed and the pattern is skipped.

The project also includes:
    - A configurable system via a `config.txt` configuration file (size, seed, display options, etc.). A default config.txt file is included in the repository and used if no custom configuration is provided.
    - ASCII visualization with color support
    - Optional animated path rendering (snake-like visualization)
    - Export of the maze structure into a file using a hexadecimal format

The code is structured to be reusable as a standalone Python package (`mazegen`).

### 👉 Algorithms

<p style="color: gold;">
🌳  Depth-First Search (DFS)
</p>

💡 Idea

DFS explores the maze by going as deep as possible before backtracking.

⚙️ How it works

        - Start from the entry cell.
        - Mark the current cell as visited.
        - Randomly choose an unvisited neighbor.
        - Remove the wall between the current cell and the chosen neighbor.
        - Move to the neighbor and repeat.
        - If no unvisited neighbors are available, backtrack to the previous cell.

📌 Characteristics

        Produces long, winding corridors.
        Few branches and many dead ends.
        Very fast and simple to implement.

<p style="color: gold;">
🌱  Prim’s Algorithm
</p>

💡 Idea

Prim’s algorithm grows the maze by expanding outward from the starting cell.

⚙️ How it works

        - Start from the entry cell and mark it as visited.
        - Add all adjacent walls to a list.
        - While there are walls in the list:
        - Pick a random wall.
        - If the cell on the opposite side is unvisited:
        - Remove the wall.
        - Mark the new cell as visited.
        - Add its walls to the list.

📌 Characteristics

        Produces more organic and natural-looking mazes.
        Many small branches.
        Balanced structure between randomness and uniformity.

<p style="color: gold;">
🧱   Kruskal’s Algorithm
</p>

💡 Idea

Kruskal’s algorithm builds the maze by connecting cells while avoiding cycles using a Union-Find structure.

⚙️ How it works

        - Treat each cell as an individual set.
        - List all walls and shuffle them randomly.
        - For each wall:
        - If the cells separated by the wall belong to different sets:
        - Remove the wall.
        - Merge the sets (union).

📌 Characteristics

        Produces evenly distributed mazes.
        No bias toward a starting point.
        Uses a disjoint-set (Union-Find) data structure.


=====================================================

| Algorithm | Style             | Key Feature       |
| --------- | ----------------- | ----------------- |
| DFS       | Long corridors    | Deep exploration  |
| Prim      | Organic structure | Expands outward   |
| Kruskal   | Uniform           | Set-based merging |

=====================================================

👉 Chosen default algorithm

The main maze generation algorithm used in this project is Depth-First Search (DFS) with backtracking.

👉 Why DFS was chosen

DFS was chosen because it is simple to implement, efficient, and produces well-structured mazes with long corridors and a single connected path when generating perfect mazes.
It also integrates naturally with recursive or stack-based backtracking, making it suitable for a reusable and modular system.
It also has low memory usage compared to other algorithms like BFS-based generation.

### 👉 Solvers

<p style="color: gold;">
Breadth-first search (BFS)
</p>

Breadth-First Search (BFS) is an algorithm used to explore a maze level by level, starting from a given point.

    1 It first explores all immediate neighbors,
    2 then the neighbors of those neighbors,
    3 and so on...

<p style="color: green;">
How it works in a maze:
</p>

The algorithm starts from the ENTRY point:

    1 You check all adjacent cells
    2 Then all cells at distance 2
    3 Then distance 3
    4 … until you reach the exit

<p align="center">
    <img src="img/image1.png" alt="BFS" width="600"/>
</p>



<p style="color: gold;">
Key property:
</p>

BFS always finds the shortest path (when all moves have equal cost)!
That’s why we use it to solve the maze.

<p align="center">
    <img src="img/image2.png" alt="BFS colors" width="600">
</p>

<p style="color: gold;">
Depth-First Search (DFS)
</p>

Depth-First Search (DFS) is an algorithm that explores a maze by going as deep as possible along one path before backtracking.

    1 It follows one path until it cannot continue,
    2 then goes back (backtracks),
    3 and tries another path.

<p style="color: green;">
How it works in a maze:
</p>

The algorithm starts from the ENTRY point:

    1 Move to a neighboring cell
    2 Continue moving forward as long as possible
    3 If you reach a dead end → go back
    4 Try a different direction
    5 Repeat until you reach the EXIT

<p align="center"> 
        <img src="img/Depth-first-tree.svg" alt="DFS" width="600">
</p>



<p style="color: gold;">
Key property:
</p>

DFS does not guarantee the shortest path, but it is simple and memory-efficient.
It is often faster than BFS in practice when the exit is far from the start.

##  💡 INSTRUCTIONS

### 👉 Configuration file ('config.txt')

This project uses a configuration file to control the behavior of the maze generator without modifying the source code.

        WIDTH=int
        HEIGHT=int
        ENTRY=x,y
        EXIT=x,y
        OUTPUT_FILE=string
        PERFECT=true|false
        SEED=int|None
        SHOW_PATH=true|false
        ANIMATE=true|false
        DELAY=float
        DISPLAY=ascii|hex|both
        ALGORITHM=dfs|prim|kruskal
        SOLVER=bfs|dfs


<p style="color: skyblue;">
Maze size
</p>
WIDTH=20  
HEIGHT=15  

Defines the dimensions of the maze grid:
- WIDTH: number of columns  
- HEIGHT: number of rows  

---


<p style="color: skyblue;">
Entry and Exit points
</p>
ENTRY=0,1  
EXIT=19,14  

Defines the starting and ending positions in the maze:
- ENTRY: coordinates of the starting cell (x, y)  
- EXIT: coordinates of the goal cell (x, y)  

---


<p style="color: skyblue;">
Output file
</p>
OUTPUT_FILE=maze.txt  

Specifies the file where the generated maze will be saved.

---


<p style="color: skyblue;">
Maze type
</p>
PERFECT=true 

Controls the structure of the maze:
- true → perfect maze (single unique solution, no loops)  
- false → imperfect maze (allows loops and multiple paths)  

---


<p style="color: skyblue;">
Random seed
</p>
SEED=None  

Controls randomness:
- None → a different maze is generated each time  
- integer value → reproducible maze generation  

---


<p style="color: skyblue;">
Path display
</p>
SHOW_PATH=true  

If enabled, displays the solution path from entry to exit.
For the MLX visualization, SHOW_PATH is set to false by default during the first generation to display the maze without the solution path initially.

---


<p style="color: skyblue;">
Animation
</p>
ANIMATE=false  
DELAY=0.01  

Controls animated visualization:
- ANIMATE: flag used for maze generation and regeneration animation (step-by-step rendering during the generation process)  
- During path display (SHOW_PATH), animation is always enabled independently of the ANIMATE flag  
- DELAY: time delay between steps (in seconds)

---


<p style="color: skyblue;">
Display mode
</p>
DISPLAY=ascii  

Defines the output visualization mode:
- ascii → terminal-based colored representation
- hex → displays the raw maze grid in hexadecimal format + ENTRY + EXIT + path 
- both → shows both ASCII visualization and hex representation
- mlx → graphical rendering using Tkinter. Displays the maze in a window with real-time visualization, including generation animation and optional solution path display.

---

<p style="color: skyblue;">
Algorithm selection
</p>

ALGORITHM=dfs  

Defines the maze generation algorithm used:

- dfs → Depth-First Search (backtracking, long corridors, single-path structure)  
- prim → Prim’s algorithm (organic growth, balanced randomness)  
- kruskal → Kruskal’s algorithm (uniform distribution using Union-Find structure)  

---

<p style="color: skyblue;">
Solver selection
</p>

SOLVER=bfs 

Defines the algorithm used to solve the maze:

- bfs → Breadth-First Search (guarantees the shortest path)  
- dfs → Depth-First Search (explores deeply, does not guarantee shortest path)

---


<p style="color: gold;">
🔥 Reusability & Module documentation
</p>

📍 Overview

The MazeGenerator class is a reusable Python module designed to generate, solve, and visualize mazes.  
It can be imported and used in any Python project independently of the rendering system.

---

📍 Chosen algorithm

The default maze generation algorithm is **Depth-First Search (DFS) with backtracking**.

---

📍 Why DFS was chosen

DFS was selected because it is simple, efficient, and produces well-structured perfect mazes with long corridors and a single connected path.  
It also integrates naturally with backtracking, making it suitable for a modular and reusable architecture.

---

📍 Features

The MazeGenerator class is fully reusable:

- Can be imported into any Python project  
- Supports custom parameters (size, seed)  
- Provides access to internal maze structure  
- Includes multiple generation algorithms (DFS, Prim, Kruskal)  
- Supports solving functionality  
- Supports perfect and imperfect mazes  

---

<p style="color: green;">
📌 Usage example:
</p>

```python
from mazegen import MazeGenerator

maze = MazeGenerator(width=10, height=10, seed=42)

maze.generate()

grid = maze.get_grid()

solution = maze.get_solution()
```

<p style="color: yellow;">
Available methods:
</p>

- get_grid() → returns maze structure
- get_solution() → returns solution path
- get_entry() → entry point
- get_exit() → exit point

---

### 👉 INSTALLATION

<p style="color: green;">
✔️ 1. Installation en environnement virtuel:
</p>

---

```bash
python3 -m venv venv
source venv/bin/activate
```
---

<p style="color: green;">
✔️ 2. Installation des outils nécessaires:
</p>

---

```bash
pip install --upgrade pip
pip install build
```
---

<p style="color: green;">
✔️ 3. Build du package:
</p>

---

```bash
python -m build
```
---

This generates:

        - dist/mazegen-1.0.0-py3-none-any.whl
        - dist/mazegen-1.0.0.tar.gz

<p style="color: green;">
✔️ 4. Installation du package:
</p>

---

```bash
pip install .
```
---

Or from built wheel:

---

```bash
pip install dist/mazegen-*.whl
```
---

<p style="color: green;">
✔️ 5. Vérification
</p>

---

```bash
python -c "import mazegen; print(mazegen.__version__)"
```
---

Maze constraints compliance

        - The maze is fully connected (no isolated cells)
        - Entry and exit are inside bounds and different
        - External borders are always closed
        - Wall consistency between adjacent cells is guaranteed
        - No open areas larger than 2x2 (3x3 blocks are forbidden)

<p style="color: mediumpurple;">
Team and project management
</p>

<p style="color: purple;">
Roles
</p>

- hgawhari: Prim generator, Kruskal generator, DFS-solver, animation, packaging
- acherpak: DFS generator, BFS-solver, animation, README

<p style="color: purple;">
Planning
</p>

- Phase 1: DFS maze generator
- Phase 2: BFS solver + solution path
- Phase 3: ASCII
- Phase 4: MLX(Tkinter)
- Phase 5: colors (ASCII + MLX)
- Phase 6: menu (terminal)
- Phase 7: buttons (MLX)
- Phase 8: animation (generation DFS)
- Phase 9: Prim maze generator
- Phase 10: Kruskal maze generator
- Phase 11: DFS solver
- Phase 12: animation (generation Kruskal + Prim)
- Phase 13: Docstrings
- Phase 14: README
- Phase 15: packaging

<p style="color: purple;">
What worked well:
</p>

- modular and scalable architecture (easy to extend with new algorithms)  
- clean separation between generation, solving, and visualization layers  
- reusable MazeGenerator module independent from UI  
- consistent configuration system via config.txt  
- support for multiple algorithms (DFS, Prim, Kruskal) and solvers (BFS, DFS)
- seed for debugging and testing
- menu (ASCII and MLX) 

<p style="color: purple;">
What could be improved:
</p>
 
- move all flags from config.txt into the in-game menu (ASCII and MLX) to allow changing the game configuration without directly editing config.txt
- add the ability to move to ASCII mode
- increase the variety of color palettes
- make the path animation smoother
- animation performance could be improved (especially during generation) 
- create a table to display the results ranking
- code duplication between generation strategies could be reduced further  
- GUI (Tkinter) could be improved for more advanced interaction and responsiveness  
- better abstraction for solver/generator pipeline could simplify extension    
- add more maze algorithms

<p style="color: purple;">
Tools used:
</p>

- Python
- Git
- VS Code
- pip / build


## 💡 RESOURCES

https://en.wikipedia.org/wiki/Maze_generation_algorithm - differents Maze generation algorithms

https://en.wikipedia.org/wiki/Depth-first_search - DFS algorithm

https://en.wikipedia.org/wiki/Kruskal%27s_algorithm - Kruskal's algorithm

https://en.wikipedia.org/wiki/Prim%27s_algorithm - Prim's algorithm

https://en.wikipedia.org/wiki/Maze-solving_algorithm - Maze-solving algorithm

https://en.wikipedia.org/wiki/Breadth-first_search - Breadth-first search (BFS)

https://en.wikipedia.org/wiki/Depth-first_search - Depth-first search (DFS)

https://coolors.co/ - Color palettes generator

### AI usage

AI was used for:
- structuring the project
- improving algorithm explanations (DFS/Prim/Kruskal/BFS)
- helping with subject clarity
- translation

