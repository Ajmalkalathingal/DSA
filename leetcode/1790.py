# def areAlmostEqual(s1, s2):
#     """
#     :type s1: str
#     :type s2: str
#     :rtype: bool
#     """
#     index = []

#     for i in range(len(s1)):
#         if s1[i] != s2[i]:
#             index.append(i)

#     if len(index) == 2:
#         i,j = index
#         return True if s1[i] == s2[j] and s2[i] == s1[j] else False

#     return True if len(index) == 0 else False       

# s1 ="bank"
# s2 ="kanb"
# #  c  a  q

# #  a  a  z


# # print(areAlmostEqual(s1,s2))  



# def check(nums):
#     """
#     :type nums: List[int]
#     :rtype: bool
#     """

#     n = len(nums)
#     count = 1
#     for i in range(2 * n):
#         # print(nums[i % n] )
#         if nums[i % n] <= nums[(1 + i) % n]:
#             count +=1
#             if count == len(nums):
#                 return True
#         else:
#             count = 1
#     return  False      

# nums = [3,4,5,1,2]

# # print(check(nums))

def maxAscendingSum(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    count = nums[0]
    res = count
    for i in range(1, len(nums)):  # Start from second element
        if nums[i] < nums[i - 1]:
            count+=nums[i]
            res = max(res, count)
        else:
            count = nums[i]   
    return res  
nums =[100,10,1]
print(maxAscendingSum(nums))

