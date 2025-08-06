def getHappyString(n, k):
    """
    :type n: int
    :type k: int
    :rtype: str
    """
    
    res = []
    char = ['a', 'b', 'c']
    
    def backtract(path):
        if len(path) == n:
            res.append(" ".join(path))
            return

        
        for c in char:
            if c not in path or path[-1] != c:
                print(res)
                backtract(path + [c])    


    backtract([])  

    return "" if len(res) < k else res[k-1]  
n = 3
k = 9
print(getHappyString(n,k))



