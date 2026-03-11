import os
import sys

class Grid:
    CELL_EMPTY = 0
    CELL_WALL = 1
    CELL_START = 2
    CELL_END = 3
    CELL_EXPLORED = 4
    CELL_PATH = 5
    CELL_CURRENT = 6

    COLORS = {
        CELL_EMPTY: "\033[0m.\033[0m",
        CELL_WALL: "\033[90m#\033[0m",
        CELL_START: "\033[92mS\033[0m",
        CELL_END: "\033[91mE\033[0m",
        CELL_EXPLORED: "\033[36m*\033[0m",
        CELL_PATH: "\033[93mO\033[0m",
        CELL_CURRENT: "\033[95m@\033[0m"
    }

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[self.CELL_EMPTY for _ in range(width)] for _ in range(height)]
        self.start = None
        self.end = None
        self.walls = set()

    def set_start(self, x, y):
        self.start = (x, y)
        self.grid[y][x] = self.CELL_START

    def set_end(self, x, y):
        self.end = (x, y)
        self.grid[y][x] = self.CELL_END

    def add_wall(self, x, y):
        if (x, y) not in (self.start, self.end):
            self.walls.add((x, y))
            self.grid[y][x] = self.CELL_WALL

    def remove_wall(self, x, y):
        if (x, y) in self.walls:
            self.walls.remove((x, y))
            self.grid[y][x] = self.CELL_EMPTY

    def set_explored(self, x, y):
        if (x, y) not in (self.start, self.end) and (x, y) not in self.walls:
            self.grid[y][x] = self.CELL_EXPLORED

    def set_path(self, x, y):
        if (x, y) not in (self.start, self.end):
            self.grid[y][x] = self.CELL_PATH

    def set_current(self, x, y):
        if (x, y) not in (self.start, self.end) and (x, y) not in self.walls:
            self.grid[y][x] = self.CELL_CURRENT

    def get_neighbors(self, x, y, allow_diagonal=True):
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        if allow_diagonal:
            directions.extend([(1, 1), (-1, -1), (1, -1), (-1, 1)])
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                if (nx, ny) not in self.walls:
                    if allow_diagonal and dx != 0 and dy != 0:
                        if (x + dx, y) in self.walls and (x, y + dy) in self.walls:
                            continue
                    neighbors.append((nx, ny))
        return neighbors

    def reset_search_state(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] in (self.CELL_EXPLORED, self.CELL_PATH, self.CELL_CURRENT):
                    self.grid[y][x] = self.CELL_EMPTY

    def draw(self):
        sys.stdout.write("\033[H")
        lines = []
        for y in range(self.height):
            row = [self.COLORS[self.grid[y][x]] for x in range(self.width)]
            lines.append(" ".join(row))
        sys.stdout.write("\n".join(lines) + "\n")
        sys.stdout.flush()

    def clear_terminal(self):
        os.system('cls' if os.name == 'nt' else 'clear')
