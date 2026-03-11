import time
import math
from .base import PathfindingAlgorithm
from utils.priority_queue import PriorityQueue

class AStar(PathfindingAlgorithm):
    def __init__(self, grid, heuristic="manhattan"):
        super().__init__(grid)
        self.heuristic_type = heuristic

    def heuristic(self, a, b):
        dx = abs(a[0] - b[0])
        dy = abs(a[1] - b[1])
        if self.heuristic_type == "manhattan":
            return dx + dy
        elif self.heuristic_type == "euclidean":
            return math.hypot(dx, dy)
        elif self.heuristic_type == "chebyshev":
            return max(dx, dy)
        return dx + dy 

    def run(self, draw_func=None):
        start_time = time.perf_counter()
        
        pq = PriorityQueue()
        pq.add_task(self.grid.start, 0)
        
        came_from = {}
        cost_so_far = {self.grid.start: 0}
        self.nodes_explored = 0

        while not pq.empty():
            current, current_priority = pq.pop_task()

            if current == self.grid.end:
                self.time_executed = (time.perf_counter() - start_time) * 1000
                self.reconstruct_path(came_from, current, draw_func)
                return True

            if current != self.grid.start:
                self.grid.set_explored(current[0], current[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)

            self.nodes_explored += 1

            for next_node in self.grid.get_neighbors(current[0], current[1], allow_diagonal=True):
                new_cost = cost_so_far[current] + 1 
                if next_node not in cost_so_far or new_cost < cost_so_far[next_node]:
                    cost_so_far[next_node] = new_cost
                    priority = new_cost + self.heuristic(next_node, self.grid.end)
                    pq.add_task(next_node, priority)
                    came_from[next_node] = current
                    if next_node != self.grid.end:
                        self.grid.set_current(next_node[0], next_node[1])

        self.time_executed = (time.perf_counter() - start_time) * 1000
        return False
