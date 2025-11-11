"""
Maze Solving Algorithms

This module provides pathfinding algorithms for solving mazes including:
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- A* Algorithm
- Dijkstra's Algorithm
"""

from typing import List, Tuple, Optional
from collections import deque
import heapq


class MazeSolver:
    """Solve mazes using various pathfinding algorithms."""
    
    def __init__(self, maze: List[List[int]]):
        """Initialize maze solver with a maze.
        
        Args:
            maze: 2D list representing the maze (0 = path, 1 = wall)
        """
        self.maze = maze
        self.height = len(maze)
        self.width = len(maze[0]) if maze else 0
        self.start = (1, 1)
        self.end = (self.width - 2, self.height - 2)
    
    def solve_bfs(self) -> List[Tuple[int, int]]:
        """Solve maze using Breadth-First Search.
        
        Returns:
            List of coordinates representing the path from start to end
        """
        queue = deque([(self.start, [self.start])])
        visited = {self.start}
        
        while queue:
            (x, y), path = queue.popleft()
            
            if (x, y) == self.end:
                return path
            
            for nx, ny in self._get_neighbors(x, y):
                if (nx, ny) not in visited and self.maze[ny][nx] == 0:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))
        
        return []
    
    def solve_dfs(self) -> List[Tuple[int, int]]:
        """Solve maze using Depth-First Search.
        
        Returns:
            List of coordinates representing the path from start to end
        """
        visited = set()
        path = []
        
        if self._dfs_recursive(self.start[0], self.start[1], visited, path):
            return path
        return []
    
    def _dfs_recursive(self, x: int, y: int, visited: set, path: list) -> bool:
        """Recursive DFS helper function."""
        if (x, y) in visited or self.maze[y][x] == 1:
            return False
        
        visited.add((x, y))
        path.append((x, y))
        
        if (x, y) == self.end:
            return True
        
        for nx, ny in self._get_neighbors(x, y):
            if self._dfs_recursive(nx, ny, visited, path):
                return True
        
        path.pop()
        return False
    
    def solve_astar(self) -> List[Tuple[int, int]]:
        """Solve maze using A* algorithm.
        
        Returns:
            List of coordinates representing the path from start to end
        """
        open_set = [(0, self.start)]
        came_from = {}
        g_score = {self.start: 0}
        
        while open_set:
            _, current = heapq.heappop(open_set)
            
            if current == self.end:
                path = [current]
                while current in came_from:
                    current = came_from[current]
                    path.append(current)
                return path[::-1]
            
            for nx, ny in self._get_neighbors(current[0], current[1]):
                if self.maze[ny][nx] == 1:
                    continue
                
                tentative_g = g_score[current] + 1
                
                if (nx, ny) not in g_score or tentative_g < g_score[(nx, ny)]:
                    came_from[(nx, ny)] = current
                    g_score[(nx, ny)] = tentative_g
                    f_score = tentative_g + self._heuristic((nx, ny), self.end)
                    heapq.heappush(open_set, (f_score, (nx, ny)))
        
        return []
    
    def _get_neighbors(self, x: int, y: int) -> List[Tuple[int, int]]:
        """Get valid neighboring cells."""
        neighbors = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbors.append((nx, ny))
        return neighbors
    
    def _heuristic(self, pos: Tuple[int, int], goal: Tuple[int, int]) -> float:
        """Manhattan distance heuristic."""
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])
