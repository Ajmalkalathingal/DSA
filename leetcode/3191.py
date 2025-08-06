def minOperations(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    def helper(nums, i):
        if nums[i] == 0:
            nums[i] = 1
        else:
            nums[i] = 0    

    res = 0

    for i in range(len(nums) - 2):
        if nums[i] == 0:
            helper(nums, i)
            helper(nums, i+1)
            helper(nums, i+2)

            res+=1

    if  nums[-2] and nums[-1] == 1:
        return res
    print(nums[-2])
    print(nums[-1])
    return -1     

nums = [0,1,1,0,1,0,0]
print(minOperations(nums))