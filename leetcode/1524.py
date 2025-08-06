def numOfSubarrays(arr):
    """
    :type arr: List[int]
    :rtype: int
    """

    mode = 10**9 + 7
    curr = 0
    odd = 0
    even = 0
    res = 0

    for n in arr:
        curr+= n
        if curr % 2 == 1:
            res = res + 1 + even % mode
            odd += 1    
        else:
            res = res + odd % mode
            even += 1  
    return res        

arr = [1,2,3,4,5,6,7]
print(numOfSubarrays(arr))