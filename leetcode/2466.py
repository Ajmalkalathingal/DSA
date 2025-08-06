
def countGoodStrings(low, high, zero, one):
    """
    :type low: int
    :type high: int
    :type zero: int
    :type one: int
    :rtype: int
    """
    
    mode = 10**9 + 7
    db = {}

    def dfs(length):
        if length > high:
            return 0

        if length in db:
            return db[length]

        db[length] = 1 if length >= low else 0
        k = dfs(length + zero) 
        b = dfs(length + one) 

        print(k,b, db)
        db[length] += dfs(length + zero) + dfs(length + one)
        print(k,b, db)

        return db[length] 

    return dfs(0)        


low = 3
high = 3
zero = 1
one = 1

print(countGoodStrings(low,high,zero,one))