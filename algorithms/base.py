import time

class PathfindingAlgorithm:
    def __init__(self, grid):
        self.grid = grid
        self.nodes_explored = 0
        self.path_length = 0
        self.time_executed = 0

    def reconstruct_path(self, came_from, current, draw_func=None):
        path = []
        while current in came_from:
            current = came_from[current]
            if current != self.grid.start:
                path.append(current)
                self.grid.set_path(current[0], current[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)
        self.path_length = len(path) + 1
        return path

    def run(self, draw_func=None):
        raise NotImplementedError
