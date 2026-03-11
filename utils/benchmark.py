import time

class Benchmark:
    def __init__(self):
        self.results = []

    def record(self, algorithm_name, time_ms, nodes_explored, path_length):
        self.results.append({
            'Algorithm': algorithm_name,
            'Time (ms)': time_ms,
            'Nodes Explored': nodes_explored,
            'Path Length': path_length
        })

    def display(self):
        print("\nBenchmark Results:")
        print(f"{'Algorithm':<20} | {'Time (ms)':<10} | {'Nodes Explored':<15} | {'Path Length':<12}")
        print("-" * 65)
        for result in self.results:
            algo = result['Algorithm']
            time_str = f"{result['Time (ms)']:.1f}ms"
            nodes = result['Nodes Explored']
            path = result['Path Length']
            print(f"{algo:<20} | {time_str:<10} | {nodes:<15} | {path:<12}")
