# def subsets(nums):
#     result = []
#     curr = []
    
#     def backtrack(i):
        
#         for i in range(i, 2):
#             print('hello')
#             curr.append(i)
#             backtrack(i + 1)
#             curr.pop() 
    
#         result.append(curr.copy())

#     backtrack(0)
#     return result

# nums = [1,2,3]
# print(subsets(nums))


import math

def minimizedMaximum(n, quantities):
    """
    :type n: int
    :type quantities: List[int]
    :rtype: int
    """
    def helper(x):
        store = 0
        for q in quantities:
            store += math.ceil(q / x)
        return store <= n

    l, r = 1, max(quantities)
    result = 0  

    while l <= r:
        x = (l + r) // 2

        if helper(x):
            result = x
            r = x - 1
        else:
            l = x + 1

    return result

n = 1
quantities = [100000]

print(minimizedMaximum(n, quantities))