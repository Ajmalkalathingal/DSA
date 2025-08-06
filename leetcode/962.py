def maxWidthRamp(nums):
    """
    :type nums: List[int]
    :rtype: int
    """

    max_width_arr = [0] * len(nums)
    cur = 0
    prev = 0

    for i in range(len(nums)-1,-1,-1):
        cur = nums[i]
        max_width_arr[i] = max(cur,prev)
        prev = max_width_arr[i]

nums = [6,0,8,2,1,5]
print(maxWidthRamp(nums))