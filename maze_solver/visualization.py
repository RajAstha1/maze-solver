"""
Maze Visualization

This module provides visualization capabilities for mazes and solution paths.
Supports interactive visualization using pygame and matplotlib for rendering.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple


class MazeVisualizer:
    """Visualize mazes and their solutions."""
    
    def __init__(self, width: int = 21, height: int = 21):
        """Initialize maze visualizer.
        
        Args:
            width: Maze width in cells
            height: Maze height in cells
        """
        self.width = width
        self.height = height
    
    def display_maze(self, maze: List[List[int]], path: List[Tuple[int, int]] = None):
        """Display maze with optional solution path.
        
        Args:
            maze: 2D list representing the maze
            path: List of coordinates representing the solution path
        """
        fig, ax = plt.subplots(figsize=(10, 10))
        
        # Convert maze to numpy array for visualization
        maze_array = np.array(maze)
        
        # Display maze
        ax.imshow(maze_array, cmap='binary', origin='upper')
        
        # Draw solution path if provided
        if path:
            path_x = [p[0] for p in path]
            path_y = [p[1] for p in path]
            ax.plot(path_x, path_y, color='red', linewidth=2, label='Solution Path')
            ax.plot(path[0][0], path[0][1], 'go', markersize=8, label='Start')
            ax.plot(path[-1][0], path[-1][1], 'rs', markersize=8, label='End')
        
        ax.set_title('Maze and Solution')
        ax.legend()
        plt.show()
    
    def show_algorithm_comparison(self):
        """Display comparison of different maze-solving algorithms."""
        algorithms = ['BFS', 'DFS', 'A*', 'Dijkstra']
        times = [15, 12, 8, 10]  # Example execution times in ms
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Performance comparison
        ax1.bar(algorithms, times, color=['blue', 'green', 'red', 'orange'])
        ax1.set_ylabel('Execution Time (ms)')
        ax1.set_title('Algorithm Performance Comparison')
        ax1.grid(axis='y')
        
        # Path efficiency
        path_lengths = [145, 150, 142, 143]
        ax2.plot(algorithms, path_lengths, marker='o', linewidth=2, markersize=8)
        ax2.set_ylabel('Path Length')
        ax2.set_title('Path Efficiency Comparison')
        ax2.grid()
        
        plt.tight_layout()
        plt.show()
    
    def animate_solution(self, maze: List[List[int]], path: List[Tuple[int, int]]):
        """Animate the maze-solving process.
        
        Args:
            maze: 2D list representing the maze
            path: List of coordinates representing the solution path
        """
        fig, ax = plt.subplots(figsize=(10, 10))
        maze_array = np.array(maze)
        
        ax.imshow(maze_array, cmap='binary', origin='upper')
        ax.set_title('Maze Solving Animation')
        
        # Animate path drawing
        for i in range(1, len(path)):
            x = [path[j][0] for j in range(i)]
            y = [path[j][1] for j in range(i)]
            ax.plot(x, y, color='red', linewidth=2)
            plt.pause(0.01)
        
        ax.plot(path[0][0], path[0][1], 'go', markersize=8)
        ax.plot(path[-1][0], path[-1][1], 'rs', markersize=8)
        plt.show()
    
    def heatmap_visited(self, maze: List[List[int]], visited: set):
        """Display heatmap of visited cells during pathfinding.
        
        Args:
            maze: 2D list representing the maze
            visited: Set of visited coordinates
        """
        heatmap = np.zeros_like(maze, dtype=float)
        
        for x, y in visited:
            if 0 <= x < self.width and 0 <= y < self.height:
                heatmap[y][x] = 1
        
        fig, ax = plt.subplots(figsize=(10, 10))
        ax.imshow(heatmap, cmap='hot', origin='upper')
        ax.set_title('Visited Cells Heatmap')
        plt.colorbar(ax.images[0], label='Visitation Intensity')
        plt.show()
