#!/usr/bin/env python3
"""
Maze Solver - Main Entry Point

A comprehensive maze solving system with multiple pathfinding algorithms
and maze generation techniques with interactive visualization.
"""

from maze_solver.visualization import MazeVisualizer
from maze_solver.generator import MazeGenerator
from maze_solver.solver import MazeSolver


def main():
    """
    Main function to run the maze solver application.
    """
    print("Welcome to Maze Solver!")
    print("\nSelect an option:")
    print("1. Generate and solve a random maze")
    print("2. Visualize maze solving algorithms")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        # Generate a random maze
        maze_gen = MazeGenerator(width=20, height=20)
        maze = maze_gen.generate_dfs()
        
        # Solve the maze
        solver = MazeSolver(maze)
        path = solver.solve_astar()
        
        print(f"\nMaze solved! Path length: {len(path)}")
        
    elif choice == "2":
        # Visualize different algorithms
        visualizer = MazeVisualizer(width=20, height=20)
        visualizer.show_algorithm_comparison()
    else:
        print("Invalid choice. Exiting.")


if __name__ == "__main__":
    main()
