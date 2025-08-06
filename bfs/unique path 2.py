
# def uniquePathsWithObstacles(obstacleGrid):
#     """
#     :type obstacleGrid: List[List[int]]
#     :rtype: int
#     """
#     R,C = len(obstacleGrid),len(obstacleGrid[0])
#     db = {(R-1,C-1) : 1}

#     if obstacleGrid[0][0] == 1 or obstacleGrid[R-1][C-1] == 1:
#         return 0

#     def bfs(r,c):
#         if r >= R or c >= C or obstacleGrid[r][c]==1:
#             return 0
#         if (r,c) in db:
#             return db[(r,c)]
#         if R-1==r  and C-1==c:
#             return 1 
        
#         h = bfs(r+1,c)
#         b = bfs(r,c+1)
#         print(h,b)
#         db[(r,c)] = h + b
#         # print(db[(r,c)]) 
#         return db[(r,c)]        

#     return bfs(0,0)

# obstacleGrid = [[0,0,0],[0,0,0],[0,0,0]]

# print(uniquePathsWithObstacles(obstacleGrid))



def fib(n, memo={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
        print(memo)
    return memo[n]

print(fib(5))