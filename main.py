import time
import random

from grid import Grid
from utils.benchmark import Benchmark

from algorithms.dijkstra import Dijkstra
from algorithms.astar import AStar
from algorithms.bidirectional_bfs import BidirectionalBFS
from algorithms.jps import JumpPointSearch
from algorithms.dstar_lite import DStarLite

def create_test_grid(width=40, height=20, obstacle_density=0.2):
    grid = Grid(width, height)
    
    start_x, start_y = (2, height // 2)
    end_x, end_y = (width - 3, height // 2)
    
    grid.set_start(start_x, start_y)
    grid.set_end(end_x, end_y)
    
    # Add random walls with a gap in the middle
    for y in range(height):
        for x in range(width):
            if random.random() < obstacle_density:
                if (x, y) != (start_x, start_y) and (x, y) != (end_x, end_y):
                    grid.add_wall(x, y)
                    
    # Ensure there's a guaranteed path
    for x in range(start_x + 1, end_x):
        grid.remove_wall(x, height // 2)

    return grid

def main():
    benchmark = Benchmark()
    grid = create_test_grid()
    
    # Save the wall configuration to reuse
    walls = grid.walls.copy()
    
    algorithms_to_run = [
        ("Dijkstra", lambda g: Dijkstra(g)),
        ("A* (Manhattan)", lambda g: AStar(g, heuristic="manhattan")),
        ("A* (Euclidean)", lambda g: AStar(g, heuristic="euclidean")),
        ("Bidirectional BFS", lambda g: BidirectionalBFS(g)),
        ("Jump Point Search", lambda g: JumpPointSearch(g)),
        ("D* Lite", lambda g: DStarLite(g))
    ]

    for name, algo_factory in algorithms_to_run:
        # Reset grid state for each algorithm but keep walls
        grid.walls = walls.copy()
        grid.reset_search_state()
        
        algo = algo_factory(grid)
        
        grid.clear_terminal()
        print(f"\n--- Running: {name} ---")
        time.sleep(1)
        
        # Simulate moving obstacles ONLY for D* Lite to showcase replanning
        if name == "D* Lite":
            print("Note: D* Lite will attempt dynamic path replanning if it encounters obstacles mid-path.")
            success = algo.run(draw_func=grid.draw, simulate_moving_obstacles=True)
        else:
            success = algo.run(draw_func=grid.draw)
        
        time.sleep(1)
        
        if success:
            benchmark.record(name, algo.time_executed, algo.nodes_explored, algo.path_length)
        else:
            benchmark.record(name, getattr(algo, 'time_executed', 0), getattr(algo, 'nodes_explored', 0), "Failed")

    grid.clear_terminal()
    benchmark.display()

if __name__ == "__main__":
    main()
