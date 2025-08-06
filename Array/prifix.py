# # num = [1,2,3,4]
# # r=0
# # sum =0

# # while r <len(num):
# #     sum += num[r]
# #     num[r] = sum
# #     r+=1
# # print(num)    

# # prifix = [0]*len(num)
# # for i in range(len(num)):
# #     su = 0

# #     for j in range(i+1):
# #         su+=num[j]
# #     prifix[i] = su 
# # print(prifix) 


# def maxFrequency(nums, k):
#     """
#     :type nums: List[int]
#     :type k: int
#     :rtype: int
#     """
#     left=0
#     total=0
#     res = 0

#     for right in range(len(nums)):
#         total+= nums[right]

#         while nums[right] * (right-left + 1) > total + k:
#             print(nums[left])
#             total-= nums[left]
#             left+=1

#         res = max(res,right-left+1)

#     return res 

# nums = [1,2,4]
# k = 5   

# p = maxFrequency(nums,k)
# print(p)


# def decode(str):
#     res = []
#     i = 0

#     while i < len(str):
#         # Find the delimiter
#         j = i
#         while str[j] != '#':
#             j += 1
#         length = int(str[i:j])
#         res.append(str[j + 1 : j + 1 + length])
#         i = j + 1 + length

#     return res

# string = "5#hello5#world5#ajmal"
# print(decode(string))


# def averageWaitingTime(customers):

#     current_time = 0
#     total_waiting_time = 0

#     for arrival,pre_time in customers:
#         if current_time < arrival:
#             current_time = arrival

#         current_time+= pre_time
#         print(current_time,'current time')
#         total_waiting_time+= current_time - arrival
#         print(total_waiting_time,'total time')

#     return total_waiting_time / len(customers) 

# customers = [[1,2],[2,5],[4,3]]  
# print(averageWaitingTime(customers))

# def averageWaitingTime(customers):
#     current_time = 0
#     total_waiting_time = 0

#     for arrival, prep_time in customers:
#         if current_time < arrival:
#             current_time = arrival

#         current_time += prep_time
#         total_waiting_time += current_time - arrival

#     return total_waiting_time / len(customers)

# customers =  [[5,2],[5,4],[10,3],[20,1]]
# print(averageWaitingTime(customers))



def sortJumbled(mapping, nums):
    """
    :type mapping: List[int]
    :type nums: List[int]
    :rtype: List[int]
    """

    res = []

    for i,n in enumerate(nums):
        c = str(n)

        mapping_data = 0

        for s in c:
            mapping_data *= 10
            data = int(s)
            mapping_data += mapping[data]


        res.append((mapping_data,i))
    res.sort() 
    print(res)
    return [ nums[p[1]] for p in res ]

mapping = [0,1,2,3,4,5,6,7,8,9]
nums = [338,38,991]
print(sortJumbled(mapping,nums))        