def minCapability( nums, k):
    """
    :type nums: List[int]
    :type k: int
    :rtype: int
    """
    cach = {}
    def backtrack(i,k):
        if i >= len(nums):
            if k:
                return float("inf")
            else:
                return 0
        if (i,k) in cach:
            print(cach,'uuu')
            return cach[(i,k)]
        res1 = max(nums[i], backtrack(i+2, k-1))
        res2 = backtrack(i+1, k)

        result = min(res1,res2)
        cach[(i,k)] = result
        print(cach) 
        return result
    
    return backtrack(0,k)    

nums = [2,3,5,9]
k = 2
print(minCapability(nums,k))


{(3, 1): 9}
{(3, 1): 9, (2, 1): 5}
{(3, 1): 9, (2, 1): 5} 
{(3, 1): 9, (2, 1): 5, (3, 2): 100}
{(3, 1): 9, (2, 1): 5, (3, 2): 100, (2, 2): 100}
{(3, 1): 9, (2, 1): 5, (3, 2): 100, (2, 2): 100, (1, 2): 9}
{(3, 1): 9, (2, 1): 5, (3, 2): 100, (2, 2): 100, (1, 2): 9, (0, 2): 5}
