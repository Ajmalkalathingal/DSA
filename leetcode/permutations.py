def permute(nums):
    """
    :type nums: List[int]
    :rtype: List[List[int]]
    """
    res = []
    curr = []

    def dfs():
        if len(nums) == len(curr):
            res.append(curr[:])

        for i in range(len(nums)):

            if nums[i] in curr:
                continue
            
            curr.append(nums[i])
            dfs()
            curr.pop() 

    dfs()
    return res 

nums = [1,2,3]
print(permute(nums))
