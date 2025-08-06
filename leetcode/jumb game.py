# def canJump(nums):
#     """
#     :type nums: List[int]
#     :rtype: bool
#     """
#     n = len(nums)
#     goal = n-1

#     for i in range(n-2, -1 , -1):
#         print(i + nums[i],"hggg")
#         if i + nums[i] >= goal:
#             goal = i
#             print(goal,"goal")

#     return goal == 0  

# nums = [2,3,1,1,4]
# print(canJump(nums))


def minLength(s):
    """
    :type s: str
    :rtype: int
    """

    stack = []

    for i in s:
        stack.append(i)
        if (len(stack)>=2 and ((stack[-2] == 'A' and stack[-1] == 'B') or 
            ( stack[-2] == 'C' and stack[-1] == 'D')
            )):
            print(stack[-1] + stack[-2])
    return len(stack)
s = "ABFCACDB"
print(minLength(s))
