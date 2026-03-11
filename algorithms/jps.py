import time
import math
from .base import PathfindingAlgorithm
from utils.priority_queue import PriorityQueue

class JumpPointSearch(PathfindingAlgorithm):
    def heuristic(self, a, b):
        return max(abs(a[0] - b[0]), abs(a[1] - b[1]))

    def jump(self, current, direction, draw_func):
        x, y = current
        dx, dy = direction
        nx, ny = x + dx, y + dy

        if nx < 0 or nx >= self.grid.width or ny < 0 or ny >= self.grid.height or (nx, ny) in self.grid.walls:
            return None

        if (nx, ny) == self.grid.end:
            return (nx, ny)

        if (nx, ny) != self.grid.start:
            self.grid.set_explored(nx, ny)
            if draw_func:
                self.nodes_explored += 1 
                draw_func()
                time.sleep(0.005) 

        if dx != 0 and dy != 0:
            if (nx - dx >= 0 and nx - dx < self.grid.width and (nx - dx, ny) in self.grid.walls and (nx, ny + dy) not in self.grid.walls) or \
               (ny - dy >= 0 and ny - dy < self.grid.height and (nx, ny - dy) in self.grid.walls and (nx + dx, ny) not in self.grid.walls):
                return (nx, ny)
            
            if self.jump((nx, ny), (dx, 0), draw_func) is not None or self.jump((nx, ny), (0, dy), draw_func) is not None:
                return (nx, ny)
        else:
            if dx != 0: 
                if (ny + 1 < self.grid.height and (nx, ny + 1) not in self.grid.walls and (nx - dx, ny + 1) in self.grid.walls) or \
                   (ny - 1 >= 0 and (nx, ny - 1) not in self.grid.walls and (nx - dx, ny - 1) in self.grid.walls):
                    return (nx, ny)
            else: 
                if (nx + 1 < self.grid.width and (nx + 1, ny) not in self.grid.walls and (nx + 1, ny - dy) in self.grid.walls) or \
                   (nx - 1 >= 0 and (nx - 1, ny) not in self.grid.walls and (nx - 1, ny - dy) in self.grid.walls):
                    return (nx, ny)

        return self.jump((nx, ny), direction, draw_func)

    def identify_successors(self, current_node, came_from, draw_func):
        successors = []
        neighbors = self.grid.get_neighbors(current_node[0], current_node[1], allow_diagonal=True)

        for neighbor in neighbors:
            dx = neighbor[0] - current_node[0]
            dy = neighbor[1] - current_node[1]
            jump_point = self.jump(current_node, (dx, dy), draw_func)
            
            if jump_point:
                successors.append(jump_point)
                
        return successors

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
                self.grid.set_current(current[0], current[1])

            successors = self.identify_successors(current, came_from, draw_func)

            for next_node in successors:
                dx = abs(next_node[0] - current[0])
                dy = abs(next_node[1] - current[1])
                dist = math.hypot(dx, dy)
                
                new_cost = cost_so_far[current] + dist
                
                if next_node not in cost_so_far or new_cost < cost_so_far[next_node]:
                    cost_so_far[next_node] = new_cost
                    priority = new_cost + self.heuristic(next_node, self.grid.end)
                    pq.add_task(next_node, priority)
                    came_from[next_node] = current

        self.time_executed = (time.perf_counter() - start_time) * 1000
        return False

    def reconstruct_path(self, came_from, current, draw_func=None):
        path = []
        full_path = []
        
        while current in came_from:
            prev = came_from[current]
            
            x1, y1 = prev
            x2, y2 = current
            dx = 1 if x2 > x1 else -1 if x2 < x1 else 0
            dy = 1 if y2 > y1 else -1 if y2 < y1 else 0
            
            cx, cy = x2, y2
            while (cx, cy) != (x1, y1):
                if (cx, cy) != self.grid.start and (cx, cy) != self.grid.end:
                    full_path.append((cx, cy))
                    self.grid.set_path(cx, cy)
                    if draw_func:
                        draw_func()
                        time.sleep(0.01)
                cx -= dx
                cy -= dy
                
            current = prev
            
        self.path_length = len(full_path) + 1
        return full_path
