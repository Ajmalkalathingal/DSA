import heapq
def maxPoints(grid, queries):
    """
    :type grid: List[List[int]]
    :type queries: List[int]
    :rtype: List[int]
    """
    ROW = len(grid)
    COL = len(grid[0])
    visited = set()
    visited.add((0,0))
    min_heap = [(grid[0][0], 0, 0)]
    qs = [(n,i) for i,n in enumerate(queries)]
    qs.sort()
    points = 0
    result = [0]* len(queries)

    for limit, index in qs:
        while min_heap and min_heap[0][0] < limit:
            value,r, c = heapq.heappop(min_heap)
            points += 1

            neig = [[r+1,c] , [r,c+1] ,[r-1,c], [r,c-1]]
            for nr, nc in neig:
                if 0 <= nr < ROW and 0 <= nc < COL and (nr, nc) not in visited:
                    heapq.heappush(min_heap , (grid[nr][nc], nr, nc))
                    visited.add((nr,nc))
                    print(1)
        result[index] = points

    return result                
grid = [[1,2,3],[2,5,7],[3,5,1]]
queries = [5,6,2]
print(maxPoints(grid,queries))    