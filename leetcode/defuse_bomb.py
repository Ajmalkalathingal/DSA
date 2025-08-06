from collections import defaultdict
# def decrypt(code, k):
#     """
#     :type code: List[int]
#     :type k: int
#     :rtype: List[int]
#     """
#     N = len(code)
#     res = [0] * N
#     curr = 0
#     l = 0

#     for r in range(N + abs(k)):
#         curr += code[r % N]

#         if r - l + 1 > abs(k):
#             curr -= code[l % N]
#             l +=1

#         if r - l + 1 == abs(k):
#             if k>0:
#                 res[(l -1) % N] = curr
#             if k<0:
#                 res[(r+1) % N] = curr
#     return res            
# code = [2,4,9,3]
# k = -2
# print(decrypt(code,k))

# 2461. Maximum Sum of Distinct Subarrays With Length K
def maximumSubarraySum(nums, k):
    """
    :type nums: List[int]
    :type k: int
    :rtype: int
    """
    res = 0
    count = defaultdict(int)
    curr = 0
    l = 0

    for r in range(len(nums)):
        curr += nums[r]
        count[nums[r]] += 1

        if r - l + 1 > k:
            count[nums[l]] -= 1
            if count[nums[l]] == 0:
                count.pop(nums[l])
            curr-= nums[l]    
            l += 1

        if len(count) ==k and r - l + 1 == k:
            res = max(curr, res)
    return res        

nums = [1,5,4,2,9,9,9]
k = 3
print(maximumSubarraySum(nums,k))


    