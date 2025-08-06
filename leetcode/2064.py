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
        return store<= n    
  

    result = 0  
    l ,r = 1 , max(quantities)

    while l <= r :
        x = (l+r) // 2

        if helper(x):
            result = x 
            r = x - 1

        else:
            l = x + 1 

    return result

n = 7
quantities =  [15,10,10]

print(minimizedMaximum(n,quantities))