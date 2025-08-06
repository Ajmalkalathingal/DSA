
def pivotArray(nums, pivot):
    """
    :type nums: List[int]
    :type pivot: int
    :rtype: List[int]
    """

    l = 0
    r = len(nums) -1
    res = [0] * len(nums) 

    l1 = 0
    l2 = len(nums) -1

    while l < len(nums):
        if nums[l] < pivot:
            res[l1] = nums[l]
            l1 += 1

        if nums[r] > pivot:
            res[l2] = nums[r]
            l2 -= 1
        l = l + 1
        r = r - 1

    while l1 <= l2:
        res[l1]  = res[l2] = pivot
        l1 += 1                         
        l2 -= 1

    return res                             
    
nums = [9,12,5,10,14,3,10]
pivot = 10
print(pivotArray(nums,pivot))