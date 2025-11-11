"""
Maze Generation Algorithms

This module provides algorithms for generating random mazes including:
- Depth-First Search (DFS)
- Recursive Backtracking
- Prim's Algorithm
- Eller's Algorithm
"""

import random
from typing import List, Tuple, Set


class MazeGenerator:
    """Generate random mazes using various algorithms."""
    
    def __init__(self, width: int, height: int):
        """Initialize maze generator with dimensions.
        
        Args:
            width: Maze width in cells
            height: Maze height in cells
        """
        self.width = width
        self.height = height
        self.maze = [[1 for _ in range(width)] for _ in range(height)]
    
    def generate_dfs(self) -> List[List[int]]:
        """Generate maze using Depth-First Search algorithm.
        
        Returns:
            2D list representing the maze (0 = path, 1 = wall)
        """
        # Initialize maze with all walls
        maze = [[1 for _ in range(self.width)] for _ in range(self.height)]
        
        # Start from top-left
        start_x, start_y = 1, 1
        maze[start_y][start_x] = 0
        
        stack = [(start_x, start_y)]
        
        while stack:
            x, y = stack[-1]
            neighbors = self._get_unvisited_neighbors(maze, x, y)
            
            if neighbors:
                nx, ny = random.choice(neighbors)
                maze[ny][nx] = 0
                maze[(y + ny) // 2][(x + nx) // 2] = 0
                stack.append((nx, ny))
            else:
                stack.pop()
        
        return maze
    
    def _get_unvisited_neighbors(self, maze: List[List[int]], x: int, y: int) -> List[Tuple[int, int]]:
        """Get unvisited neighboring cells.
        
        Args:
            maze: Current maze state
            x: Current x coordinate
            y: Current y coordinate
            
        Returns:
            List of unvisited neighbor coordinates
        """
        neighbors = []
        directions = [(0, -2), (2, 0), (0, 2), (-2, 0)]
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < self.width - 1 and 1 <= ny < self.height - 1:
                if maze[ny][nx] == 1:
                    neighbors.append((nx, ny))
        
        return neighbors
