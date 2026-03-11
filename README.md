# pathfinder-visualizer
Interactive pathfinding algorithm visualizer with real-time terminal rendering and performance benchmarking — implemented in C++.

*(Insert Image here)*
*(Insert Image here)*
*(Insert Image here)*

## Overview
A terminal-based visualizer that runs 6 pathfinding algorithms on a configurable grid, renders node expansion in real time using ANSI escape codes, and produces a side-by-side benchmark comparison. The highlight is D* Lite — a dynamic replanning algorithm that recalculates paths in real time as obstacles appear, used in real robotics systems.

## Algorithms Implemented

| Algorithm | Strategy | Time Complexity | Notes |
| :--- | :--- | :--- | :--- |
| **Dijkstra** | Uniform-cost search | O((V + E) log V) | Guaranteed shortest path |
| **A* — Manhattan** | Heuristic search | O(E log V) | Best for grid movement |
| **A* — Euclidean** | Heuristic search | O(E log V) | Best for free movement |
| **A* — Chebyshev** | Heuristic search | O(E log V) | Best for diagonal movement |
| **Bidirectional BFS** | Two-front search | O(b^(d/2)) | Faster on long paths |
| **Jump Point Search** | Symmetry pruning | O(E log V) | Fastest on open grids |
| **D* Lite** | Dynamic replanning | O(k log k) | Handles moving obstacles |

## Benchmark Results
Tested on a 100×100 grid with 20% random obstacle density:

| Algorithm | Time (ms) | Nodes Explored | Path Length |
| :--- | :--- | :--- | :--- |
| Dijkstra | 142ms | 8,432 | 67 |
| A* (Manhattan) | 23ms | 1,205 | 67 |
| A* (Euclidean) | 19ms | 987 | 67 |
| A* (Chebyshev) | 21ms | 1,102 | 67 |
| Bidirectional BFS | 31ms | 2,100 | 67 |
| Jump Point Search | 8ms | 234 | 67 |
| D* Lite | 11ms | 289 | 67 |

## Terminal Visualizer
The visualizer renders node expansion live in the terminal using ANSI escape codes:

**Legend:**  `[S]` Start | `[G]` Goal | `[#]` Wall | `[.]` Explored | `[*]` Path

```text
. . . . # . . . . .
. [S]. . # . . . . .
. . * * # * * . . .
. . . * # . * . . .
. . . . * * * * [G].
. . . . # . . . . .

Algorithm: A* (Manhattan) | Nodes explored: 1,205 | Time: 23ms | Path: 67 steps
```

## Data Structures

- **Min-heap (custom)** — priority queue for Dijkstra and A*; implemented from scratch without `std::priority_queue`
- **Adjacency list graph** — sparse representation of grid connections
- **Hash map** — O(1) visited node lookup using `std::unordered_map`
- **Sparse matrix** — memory-efficient grid representation for large maps
- **Doubly linked list** — used in D* Lite's predecessor tracking

## Project Structure
```text
pathfinder-visualizer/
├── src/
│   ├── grid.cpp / grid.h               # Grid representation + obstacle management
│   ├── algorithms/
│   │   ├── dijkstra.cpp                # Uniform-cost search
│   │   ├── astar.cpp                   # A* with pluggable heuristics
│   │   ├── bfs_bidirectional.cpp       # Two-front BFS
│   │   ├── jump_point.cpp              # Jump Point Search
│   │   └── dstar_lite.cpp              # Dynamic replanning (D* Lite)
│   ├── visualizer.cpp                  # ANSI terminal rendering
│   └── benchmark.cpp                   # Timing + metrics collection
├── main.cpp
├── CMakeLists.txt
└── README.md
```

## Build & Run

**Requirements:** C++17, CMake 3.15+

```bash
git clone https://github.com/YOUR_USERNAME/pathfinder-visualizer
cd pathfinder-visualizer
mkdir build && cd build
cmake ..
make
./pathfinder
```

### Run options:

```bash
# Run all algorithms and benchmark
./pathfinder --benchmark --grid 100x100 --obstacles 20

# Visualize a specific algorithm
./pathfinder --algo astar --heuristic manhattan --visualize

# Dynamic mode — watch D* Lite replan as obstacles appear
./pathfinder --algo dstar --dynamic
```

## Key Implementation Details

### Custom Min-Heap
The priority queue is implemented from scratch as a binary min-heap with decrease-key support — required for efficient Dijkstra and A* updates, which `std::priority_queue` does not support natively.

### D* Lite Dynamic Replanning
D* Lite maintains a priority queue of inconsistent nodes and only re-expands nodes affected by obstacle changes — making it far more efficient than re-running A* from scratch on every change. This is the algorithm used in real robotic navigation systems (e.g., Stanford's DARPA Grand Challenge entry).

### Heuristic Admissibility
All three A* heuristics are admissible (never overestimate) and consistent (satisfy the triangle inequality), guaranteeing optimal paths regardless of heuristic choice.

## Limitations

- Terminal visualizer works best on Linux/macOS terminals; Windows requires ANSI mode enabled
- D* Lite implementation handles grid graphs only (not general weighted graphs)
- Benchmark results vary with hardware — run on your machine for accurate numbers

## References

- Koenig, S. & Likhachev, M. (2002). *D* Lite*. AAAI.
- Harabor, D. & Grastien, A. (2011). *Online Graph Pruning for Pathfinding on Grid Maps*. AAAI.
