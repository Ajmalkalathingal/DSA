# def longestCommonPrefix(strs):
#     """
#     :type strs: List[str]
#     :rtype: str
#     """
#     strs.sort()
    
#     min_str = strs[0]
#     max_str = strs[-1]

#     i = 0
#     s =""
#     while i < len(min_str):
#         if min_str[i] != max_str[i]:
#             return s
        
#         s += min_str[i]   
#         i+=1        

#     return s

# strs = ["flower","flow","flight"]  
# print(longestCommonPrefix(strs))


def resultsArray(nums, k):
    """
    :type nums: List[int]
    :type k: int
    :rtype: List[int]
    """
    
    res = []
    l = 0
    count = 1
    [1,2,3,4,3,2,5]
    for r in range (len(nums)):
        if r>0 and nums[r-1] +1 == nums[r]:
            count +=1

        if r-l + 1 > k:
            if nums[l]+1 == nums[l+1]:
                count -=1
            l+=1

        if r-l+1 == k:
            if count == k :
                res.append(nums[r])
                print(nums[r],"oii")
            else:
                res.append(-1)
                
    return res
nums = [1,2,3,4,3,2,5]
k = 3
print(resultsArray(nums,k))