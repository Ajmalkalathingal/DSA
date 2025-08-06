
'''
2290. Minimum Obstacle Removal to Reach Corner
Hard
Topics
Companies
Hint
You are given a 0-indexed 2D integer array grid of size m x n. Each cell has one of two values:

0 represents an empty cell,
1 represents an obstacle that may be removed.
You can move up, down, left, or right from and to an empty cell.

Return the minimum number of obstacles to remove so you can move from the upper left corner (0, 0) to the lower right corner (m - 1, n - 1).
'''

import heapq

def minimumObstacles(grid):
    """
    :type grid: List[List[int]]
    :rtype: int
    """

    Row, Col = len(grid) , len(grid[0])

    min_heap = [(0 , 0 , 0)] # obstacles , row , col
    visited = set([(0,0)])

    while min_heap:
        obstacle , row , col = heapq.heappop(min_heap)

        if (row , col) == (Row-1, Col-1):
            return obstacle
        
        dirc = [[row+1,col] ,[row-1,col] ,[row,col+1],[row,col-1]]

        for r, c in dirc:
            if (r, c) in visited or r==Row or r<0 or  c==Col or c<0:
                continue

            heapq.heappush(min_heap,(obstacle + grid[r][c], r,  c))
            visited.add((r, c))

    return -1        

grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]
print(minimumObstacles(grid))