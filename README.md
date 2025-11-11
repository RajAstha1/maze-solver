# Maze Solver

A comprehensive maze solving system built with Python that implements multiple pathfinding algorithms and maze generation techniques with interactive visualization.

## Features

### Pathfinding Algorithms
- **Breadth-First Search (BFS)**: Finds the shortest path in unweighted graphs
- **Depth-First Search (DFS)**: Explores as far as possible along each branch
- **A* Algorithm**: Heuristic-based pathfinding for optimal path finding
- **Dijkstra's Algorithm**: Finds shortest path with weighted edges
- **Bidirectional Search**: Searches from start and end simultaneously

### Maze Generation
- **Recursive Backtracking**: Creates mazes using depth-first search
- **Prim's Algorithm**: Generates mazes using minimum spanning tree
- **Kruskal's Algorithm**: Uses randomized union-find for maze generation
- **Cellular Automata**: Generates organic-looking mazes

### Visualization
- Interactive GUI with pygame
- Step-by-step algorithm visualization
- Real-time pathfinding animation
- Performance metrics and statistics

## Prerequisites

- Python 3.8+
- pygame
- numpy
- matplotlib

## Installation

```bash
git clone https://github.com/RajAstha1/maze-solver.git
cd maze-solver
pip install -r requirements.txt
```

## Usage

### Run the Interactive Visualizer
```bash
python main.py
```

### Run Specific Algorithms
```bash
python -m maze_solver.algorithms.astar
python -m maze_solver.algorithms.bfs
python -m maze_solver.algorithms.dfs
```

### Generate Mazes
```bash
python -m maze_solver.generators.recursive_backtrack
python -m maze_solver.generators.prims
```

## Project Structure

```
maze-solver/
├── maze_solver/
│   ├── __init__.py
│   ├── maze.py                 # Core maze data structure
│   ├── algorithms/
│   │   ├── bfs.py
│   │   ├── dfs.py
│   │   ├── astar.py
│   │   ├── dijkstra.py
│   │   └── bidirectional.py
│   ├── generators/
│   │   ├── recursive_backtrack.py
│   │   ├── prims.py
│   │   ├── kruskal.py
│   │   └── cellular_automata.py
│   └── visualization/
│       ├── visualizer.py
│       └── renderer.py
├── tests/
│   ├── test_algorithms.py
│   └── test_generators.py
├── main.py                     # Entry point
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. **Maze Generation**: Choose an algorithm to generate a random maze
2. **Algorithm Selection**: Pick a pathfinding algorithm
3. **Visualization**: Watch the algorithm solve the maze in real-time
4. **Statistics**: View performance metrics like nodes explored and path length

## Algorithms Explained

### BFS (Breadth-First Search)
- Explores level by level
- Guarantees shortest path
- Best for unweighted mazes

### DFS (Depth-First Search)
- Explores deeply before backtracking
- Memory efficient
- May not find shortest path

### A* Algorithm
- Uses heuristics (Manhattan distance)
- More efficient than BFS
- Optimal for weighted mazes

### Dijkstra's Algorithm
- Finds shortest path to all nodes
- Works with weighted edges
- Similar to A* without heuristic

## Performance Comparison

Algorithm | Time Complexity | Space Complexity | Optimality
----------|-----------------|------------------|-------------
BFS       | O(V + E)        | O(V)             | Yes
DFS       | O(V + E)        | O(h)             | No
A*        | O(E)            | O(V)             | Yes
Dijkstra  | O((V+E)logV)    | O(V)             | Yes

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

This project is open source and available under the MIT License.

## Author

RajAstha1

## Acknowledgments

- Pygame library for visualization
- Algorithm tutorials and resources
- Open-source community
