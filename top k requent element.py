# import heapq
# from collections import Counter


# def topKFrequent(nums, k):

#     freq = Counter(nums)
    
#     res = []
#     for key, val in freq.items():
#         heapq.heappush(res, (key,val))
#         if len(res)>k:
#             heapq.heappop(res)
#     return [count for num,count in res]  


# nums = [1,1,1,2,2,3]
# k = 2

# print(topKFrequent(nums,k))

def zero(matrix):
    row,col = set(),set()
    Row,Col = len(matrix), len(matrix[0])

    for r in range(Row):
        for c in range(Col):
            if matrix[r][c] == 0:
                row.add(r)
                col.add(c)
    print(row, col)
    for r in range(Row):
        for c in range(Col):
            print(f'r {r} and c {c}')
            if r in row or c in col:
                matrix[r][c] = 0          

    return matrix

matrix = [
    [1,1,1],
    [1,1,1],
    [1,0,1]
]

[[1, 0, 1],
 [1, 0, 1],
 [0, 0, 0]]

print(zero(matrix))