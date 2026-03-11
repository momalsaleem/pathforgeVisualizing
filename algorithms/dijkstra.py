import time
from .base import PathfindingAlgorithm
from utils.priority_queue import PriorityQueue

class Dijkstra(PathfindingAlgorithm):
    def run(self, draw_func=None):
        start_time = time.perf_counter()
        
        pq = PriorityQueue()
        pq.add_task(self.grid.start, 0)
        
        came_from = {}
        cost_so_far = {self.grid.start: 0}
        self.nodes_explored = 0

        while not pq.empty():
            current, current_cost = pq.pop_task()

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
                    pq.add_task(next_node, new_cost)
                    came_from[next_node] = current
                    if next_node != self.grid.end:
                        self.grid.set_current(next_node[0], next_node[1])

        self.time_executed = (time.perf_counter() - start_time) * 1000
        return False
