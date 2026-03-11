import time
import math
from .base import PathfindingAlgorithm
from utils.priority_queue import PriorityQueue

class DStarLite(PathfindingAlgorithm):
    def __init__(self, grid):
        super().__init__(grid)
        self.km = 0
        self.rhs = {}
        self.g = {}
        self.pq = PriorityQueue()
        self.start = grid.start
        self.goal = grid.end

    def heuristic(self, a, b):
        dx = abs(a[0] - b[0])
        dy = abs(a[1] - b[1])
        return dx + dy 

    def calculate_key(self, s):
        min_g_rhs = min(self.g.get(s, float('inf')), self.rhs.get(s, float('inf')))
        return (min_g_rhs + self.heuristic(self.start, s) + self.km, min_g_rhs)

    def update_vertex(self, u):
        if u != self.goal:
            min_rhs = float('inf')
            for neighbor in self.grid.get_neighbors(u[0], u[1], allow_diagonal=True):
                cost = 1 
                min_rhs = min(min_rhs, cost + self.g.get(neighbor, float('inf')))
            self.rhs[u] = min_rhs

        if u in self.pq.entry_finder:
            self.pq.remove_task(u)

        if self.g.get(u, float('inf')) != self.rhs.get(u, float('inf')):
            self.pq.add_task(u, self.calculate_key(u))

    def compute_shortest_path(self, draw_func=None):
        while not self.pq.empty():
            u, k_old = self.pq.pop_task()
            self.nodes_explored += 1
            
            if u != self.start and u != self.goal:
                self.grid.set_explored(u[0], u[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)

            k_new = self.calculate_key(u)

            if k_old < k_new:
                self.pq.add_task(u, k_new)
            elif self.g.get(u, float('inf')) > self.rhs.get(u, float('inf')):
                self.g[u] = self.rhs[u]
                for neighbor in self.grid.get_neighbors(u[0], u[1], allow_diagonal=True):
                    self.update_vertex(neighbor)
            else:
                self.g[u] = float('inf')
                self.update_vertex(u)
                for neighbor in self.grid.get_neighbors(u[0], u[1], allow_diagonal=True):
                    self.update_vertex(neighbor)

            if self.pq.empty() or (self.pq.get_priority(u) >= self.calculate_key(self.start) and self.rhs.get(self.start, float('inf')) == self.g.get(self.start, float('inf'))):
                break

    def run(self, draw_func=None, simulate_moving_obstacles=False):
        start_time = time.perf_counter()
        
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                self.rhs[(x, y)] = float('inf')
                self.g[(x, y)] = float('inf')

        self.rhs[self.goal] = 0
        self.pq.add_task(self.goal, self.calculate_key(self.goal))
        
        self.nodes_explored = 0
        self.compute_shortest_path(draw_func)

        current = self.start
        path_nodes = []

        while current != self.goal:
            if current != self.start:
                path_nodes.append(current)
                self.grid.set_path(current[0], current[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)

            min_cost = float('inf')
            next_node = None
            for neighbor in self.grid.get_neighbors(current[0], current[1], allow_diagonal=True):
                cost = 1 + self.g.get(neighbor, float('inf'))
                if cost < min_cost:
                    min_cost = cost
                    next_node = neighbor

            if next_node is None:
                self.time_executed = (time.perf_counter() - start_time) * 1000
                return False 

            if simulate_moving_obstacles and len(path_nodes) == 5:
                # Dynamic replanning simulation
                obs_x, obs_y = next_node
                self.grid.add_wall(obs_x, obs_y)
                if draw_func:
                    draw_func()
                    time.sleep(0.5) 
                
                self.km += self.heuristic(self.start, current)
                self.start = current 
                
                self.update_vertex((obs_x, obs_y))
                for n in self.grid.get_neighbors(obs_x, obs_y, allow_diagonal=True):
                    self.update_vertex(n)
                    
                self.compute_shortest_path(draw_func)
                
                for px, py in path_nodes:
                    self.grid.grid[py][px] = self.grid.CELL_EMPTY
                path_nodes = []
                next_node = self.start 

            current = next_node

        self.path_length = len(path_nodes) + 1
        self.time_executed = (time.perf_counter() - start_time) * 1000
        return True
