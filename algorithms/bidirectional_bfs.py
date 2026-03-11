import time
from collections import deque
from .base import PathfindingAlgorithm

class BidirectionalBFS(PathfindingAlgorithm):
    def reconstruct_bidirectional_path(self, came_from_start, came_from_end, meeting_node, draw_func=None):
        path = []
        
        current = meeting_node
        while current in came_from_start:
            if current != self.grid.start and current != self.grid.end:
                path.append(current)
                self.grid.set_path(current[0], current[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)
            current = came_from_start[current]
            
        path.reverse()
        
        current = came_from_end.get(meeting_node)
        while current and current in came_from_end:
            if current != self.grid.start and current != self.grid.end:
                path.append(current)
                self.grid.set_path(current[0], current[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)
            current = came_from_end[current]
            
        self.path_length = len(path) + 1
        return path

    def run(self, draw_func=None):
        start_time = time.perf_counter()
        
        if not self.grid.start or not self.grid.end:
            return False

        q_start = deque([self.grid.start])
        q_end = deque([self.grid.end])
        
        came_from_start = {self.grid.start: None}
        came_from_end = {self.grid.end: None}
        
        visited_start = {self.grid.start}
        visited_end = {self.grid.end}
        
        self.nodes_explored = 0

        while q_start and q_end:
            current_start = q_start.popleft()
            
            if current_start != self.grid.start:
                self.grid.set_explored(current_start[0], current_start[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)
            self.nodes_explored += 1

            for next_node in self.grid.get_neighbors(current_start[0], current_start[1], allow_diagonal=True):
                if next_node in visited_end:
                    came_from_start[next_node] = current_start
                    self.time_executed = (time.perf_counter() - start_time) * 1000
                    self.reconstruct_bidirectional_path(came_from_start, came_from_end, next_node, draw_func)
                    return True
                
                if next_node not in visited_start:
                    visited_start.add(next_node)
                    came_from_start[next_node] = current_start
                    q_start.append(next_node)
                    if next_node != self.grid.end:
                        self.grid.set_current(next_node[0], next_node[1])

            current_end = q_end.popleft()
            
            if current_end != self.grid.end:
                self.grid.set_explored(current_end[0], current_end[1])
                if draw_func:
                    draw_func()
                    time.sleep(0.01)
            self.nodes_explored += 1

            for next_node in self.grid.get_neighbors(current_end[0], current_end[1], allow_diagonal=True):
                if next_node in visited_start:
                    came_from_end[next_node] = current_end
                    self.time_executed = (time.perf_counter() - start_time) * 1000
                    self.reconstruct_bidirectional_path(came_from_start, came_from_end, next_node, draw_func)
                    return True
                
                if next_node not in visited_end:
                    visited_end.add(next_node)
                    came_from_end[next_node] = current_end
                    q_end.append(next_node)
                    if next_node != self.grid.start:
                        self.grid.set_current(next_node[0], next_node[1])

        self.time_executed = (time.perf_counter() - start_time) * 1000
        return False
