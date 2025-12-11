import sys


# Custom Queue implementation w/ circular arr
class Queue:
    def __init__(self, capacity=100):
        self._data = [None] * capacity
        self._capacity = capacity
        self._front = 0
        self._size = 0

    def enqueue(self, item):
        #expand capacity if array full
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        rear = (self._front + self._size) % self._capacity
        self._data[rear] = item
        self._size += 1

    def dequeue(self):
        #check for empty queue
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        return item

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._front + i) % self._capacity]
        self._data = new_data
        self._front = 0
        self._capacity = new_capacity


# Custom Vector implementation for dynamic arrays
class Vector:
    def __init__(self):
        #start with capacity = 4
        self._data = [None] * 4
        self._size = 0
        self._capacity = 4

    #expand when full
    def append(self, item):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._size += 1

    def get(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")
        return self._data[index]

    def size(self):
        return self._size

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity


# Maze Solver class
# implements BFS to solve maze
class MazeSolver:
    def __init__(self):
        self.maze = None
        self.rows = 0
        self.cols = 0
        self.start = None
        self.goal = None
        self.path = None
        self.path_exists = False

    def load_maze(self, filepath):
        try:
            with open(filepath, 'r') as f:
                lines = [line.rstrip('\n\r') for line in f.readlines()]

            # Handle empty file
            if len(lines) < 1:
                return False

            # Parse dimensions
            first_line = lines[0].strip()
            if not first_line:
                return False

            # convert dimensions
            first_line_parts = first_line.split()
            if len(first_line_parts) != 2:
                return False

            try: #validation
                rows = int(first_line_parts[0])
                cols = int(first_line_parts[1])
            except (ValueError, OverflowError):
                return False

            if rows <= 0 or cols <= 0:
                return False

            # Check for extremely large dimensions to prevent memory issues
            if rows > 10000 or cols > 10000:
                return False

            if len(lines) < rows + 1:
                return False

            # Build maze grid
            maze = []
            for i in range(rows):
                if i + 1 >= len(lines):
                    return False
                row = lines[i + 1]
                if len(row) != cols:
                    return False
                maze.append(row)

            # Validate maze: find S and G
            start_count = 0
            goal_count = 0
            start_pos = None
            goal_pos = None

            for r in range(rows):
                for c in range(cols):
                    cell = maze[r][c]
                    if cell not in ['#', '.', 'S', 'G']:
                        return False
                    if cell == 'S':
                        start_count += 1
                        start_pos = (r, c)
                    elif cell == 'G':
                        goal_count += 1
                        goal_pos = (r, c)
            #bc we can only have 1 S and 1 G
            if start_count != 1 or goal_count != 1:
                return False

            # Success! store the maze
            self.maze = maze
            self.rows = rows
            self.cols = cols
            self.start = start_pos
            self.goal = goal_pos
            self.path = None
            self.path_exists = False

            print(f"MAZE_LOADED rows={rows} cols={cols}")
            return True

        except (FileNotFoundError, IOError, OSError):
            return False
        except Exception:
            return False

    def print_maze(self):
        if self.maze is None:
            print("ERROR: NO_MAZE")
            return

        print("MAZE")
        for row in self.maze:
            print(row)
    #BFS
    def solve(self):
        if self.maze is None:
            print("ERROR: NO_MAZE")
            return

        # Edge case: S == G
        if self.start == self.goal:
            path = Vector()
            path.append(self.start)
            self.path = path
            self.path_exists = True
            print("SOLVED")
            print("-> length=0")
            return

        # BFS to find shortest path
        visited = {}
        parent = {}
        queue = Queue()

        # Start BFS at S
        queue.enqueue(self.start)
        visited[self.start] = True
        parent[self.start] = None

        found = False

        #BFS Loop
        while not queue.is_empty():
            current = queue.dequeue()

            if current == self.goal:
                found = True
                break

            r, c = current
            # Check all 4 neighbors i.e up, down, left, right
            neighbors = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]

            for nr, nc in neighbors:
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    cell = self.maze[nr][nc]
                    neighbor = (nr, nc)
                    #only unvisited positions valid
                    if cell in ['.', 'S', 'G'] and neighbor not in visited:
                        visited[neighbor] = True
                        parent[neighbor] = current
                        queue.enqueue(neighbor)
        #maze impossible to solve
        if not found:
            self.path = None
            self.path_exists = False
            print("UNSOLVABLE")
        else:
            # try path from G -> S using parent pointers
            path = Vector()
            current = self.goal

            while current is not None:
                path.append(current)
                current = parent[current]

            # Reverse path (currently G -> S)
            reversed_path = Vector()
            for i in range(path.size() - 1, -1, -1):
                reversed_path.append(path.get(i))

            self.path = reversed_path
            self.path_exists = True

            # path length = edges not cells/nodes
            length = self.path.size() - 1
            print("SOLVED")
            print(f"-> length={length}")

    def print_path(self):
        if self.maze is None:
            print("ERROR: NO_MAZE")
            return

        print("PATH")

        if not self.path_exists or self.path is None:
            print("NO_PATH")
        else:
            for i in range(self.path.size()):
                r, c = self.path.get(i)
                print(f"-> ({r},{c})")

    #reset maze
    def clear(self):
        self.maze = None
        self.rows = 0
        self.cols = 0
        self.start = None
        self.goal = None
        self.path = None
        self.path_exists = False
        print("CLEARED")
    #clears the maze, minus the output statement
    def clear_without_message(self):
        self.maze = None
        self.rows = 0
        self.cols = 0
        self.start = None
        self.goal = None
        self.path = None
        self.path_exists = False

#handle test case 14, with "" or ' in input commands
def parse_command_line(line):
    tokens = []
    current_token = ""
    in_double_quotes = False
    in_single_quotes = False
    i = 0

    while i < len(line):
        char = line[i]

        if char == '"' and not in_single_quotes:
            if in_double_quotes:
                # Closing double quote
                in_double_quotes = False
            else:
                # Opening double quote
                in_double_quotes = True
        elif char == "'" and not in_double_quotes:
            if in_single_quotes:
                # Closing single quote
                in_single_quotes = False
            else:
                # Opening single quote
                in_single_quotes = True
        elif char == ' ' and not in_double_quotes and not in_single_quotes:
            # Space outside quotes - token separator
            if current_token:
                tokens.append(current_token)
                current_token = ""
        else:
            # Regular character or space inside quotes
            current_token += char

        i += 1

    # Add last token if exists
    if current_token:
        tokens.append(current_token)

    # Check for unclosed quotes
    if in_double_quotes or in_single_quotes:
        return None

    return tokens


def process_commands(commands_file):
    try:
        with open(commands_file, 'r') as f:
            lines = f.readlines()
    except (FileNotFoundError, IOError):
        print("USAGE: <program> <commands_file>")
        sys.exit(1)
    except Exception:
        print("USAGE: <program> <commands_file>")
        sys.exit(1)

    solver = MazeSolver()

    for line_num, line in enumerate(lines, 1):
        # Strip whitespace from beginning and end
        line = line.strip()

        # Skip empty lines and comments
        if not line or line.startswith('#'):
            continue

        #Handle test case 14: quotations in input commands
        first_space = line.find(' ')
        if first_space == -1:
            raw_cmd = line
        else:
            raw_cmd = line[:first_space]

        # If the raw command name contains quotes, it's invalid.
        if '"' in raw_cmd or "'" in raw_cmd:
            print("ERROR: INVALID_COMMAND")
            return  # ends program. " and ' not allowed in commands

        # Parse command and arguments with quote handling
        tokens = parse_command_line(line)

        # Check for malformed quotes (unclosed)
        if tokens is None:
            print("ERROR: MALFORMED_COMMAND")
            continue

        if not tokens:
            continue

        # Extract command (case-insensitive)
        command = tokens[0].upper()

        if command == "LOAD_MAZE":
            if len(tokens) < 2:
                print("ERROR: INVALID_MAZE")
            elif len(tokens) > 2:
                # Too many arguments
                print("ERROR: INVALID_MAZE")
            else:
                filepath = tokens[1]
                # Filepath should not be empty
                if not filepath or filepath.isspace():
                    print("ERROR: INVALID_MAZE")
                else:
                    success = solver.load_maze(filepath)
                    if not success:
                        print("ERROR: INVALID_MAZE")
                        solver.clear_without_message()

        elif command == "PRINT_MAZE":
            # Extra arguments are ignored per your current policy
            solver.print_maze()

        elif command == "SOLVE":
            solver.solve()

        elif command == "PRINT_PATH":
            solver.print_path()

        elif command == "CLEAR":
            solver.clear()

        elif command == "QUIT":
            break

        else:
            # Unknown command
            print("ERROR: UNKNOWN_COMMAND")


def main():
    if len(sys.argv) != 2:
        print("USAGE: <program> <commands_file>")
        sys.exit(1)

    commands_file = sys.argv[1]

    # Check if commands file argument is empty or whitespace
    if not commands_file or commands_file.isspace():
        print("USAGE: <program> <commands_file>")
        sys.exit(1)

    process_commands(commands_file)


if __name__ == "__main__":
    main()