# Maze Solver — README  
## *By Richard Phan*

### Description  
#### This is a command-line python program that loads grid-based maze files, performs **shortest-path search using Breadth-First Search (BFS)** built entirely from scratch (no Python queue, deque, heapq, or graph libraries), and prints both the shortest path length and the full coordinate path from **S** (start) to **G** (goal).  
Again, this is a CLI program, so it is non-interactive (user doesn't input anything).

---

### Maze Representation, BFS, Queue, and Vector Design & Invariants

#### **Maze Grid**  
- Stored internally as a fixed-size list of strings: `maze[r][c]` gives a single character from `{ '#', '.', 'S', 'G' }`.  
- Coordinates use **0-based indexing**; `(row, col)` defines a vertex if the cell is walkable.  
**Invariants:**  
- Exactly one `S` and one `G` exist.  
- Each row has exactly `cols` characters.  
- Dimensions (`rows`, `cols`) match the file header.

#### **Implicit Graph (No adjacency lists)**  
- Neighbors are computed dynamically: for each `(r,c)`, check **up, down, left, right**.  
**Invariant:**  
- Edges connect only orthogonally adjacent walkable cells.

#### **Queue (FIFO)**  
- Implemented as a **circular array**: `enqueue`, `dequeue`, `size`, and auto-resize.  
**Invariants:**  
- `0 ≤ size ≤ capacity`.  
- Front pointer always indexes the next element to remove.

#### **Vector (Dynamic Array)**  
- Manual-resize dynamic array for storing reconstructed paths.  
**Invariants:**  
- `_size` tracks number of items; items live only in `[0 .. _size-1]`.  
- Capacity doubles when full.

#### **Breadth-First Search (BFS)**  
- Uses custom `Queue`, stores `visited` and `parent` via dicts (allowed for auxiliary lookup).  
- Explores in layers until `G` is found or search space is exhausted.  
- Reconstructs path from `G` back to `S` using parent pointers, then reverses using a `Vector`.  
**Invariants:**  
- BFS queue holds only valid, unvisited walkable cells.  
- If path contains `k` cells, printed **length = k − 1**.

---

### Run Instructions

Run in IDE of choice (Pycharm, vs code):

```
python3 main.py commands.txt
```

- The argument must be a valid **commands file** in the same directory as `main.py`.  
- Missing or unreadable paths print:
  ```
  USAGE: <program> <commands_file>
  ```
- Program is **non-interactive**; it processes the file and exits.  
- Lines beginning with `#` are ignored (except inline comments). Quoted arguments are supported.

---

## Commands

### LOAD_MAZE mazeName
- Loads and validates a maze file.  
- Success:  
  ```
  MAZE_LOADED rows=R cols=C
  ```  
- Failure:  
  ```
  ERROR: INVALID_MAZE
  ```

### PRINT_MAZE
- Prints the maze exactly, or `ERROR: NO_MAZE`.

### SOLVE
- Runs BFS to compute the shortest path.  
- Solvable:  
  ```
  SOLVED
  -> length=L
  ```  
- Unsolvable: `UNSOLVABLE`  
- No maze: `ERROR: NO_MAZE`

### PRINT_PATH
- After a successful solve:
  ```
  PATH
  -> (r,c)
  ...
  ```  
- If no path exists:
  ```
  PATH
  NO_PATH
  ```  
- If no maze: `ERROR: NO_MAZE`

### CLEAR
- Removes maze and path state; prints `CLEARED`.

### QUIT
- Ends program

---

## Test Transcript  
See `sample_output_edge_cases.txt` for test transcript that handles all edge cases
