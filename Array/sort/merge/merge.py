def merge(arr1,arr2):
    a1 = len(arr1)
    a2 = len(arr2)
    i,j = 0,0
    new_list = []

    while i < a1 and j < a2:
        if arr1[i] < arr2[j]:
            new_list.append(arr1[i])
            i = i + 1
        else:
            new_list.append(arr2[j])
            j = j + 1

    # Append the remaining elements of arr1, if any
    while i < a1:
        new_list.append(arr1[i])
        i = i + 1

    # Append the remaining elements of arr2, if any
    while j < a2:
        new_list.append(arr2[j])
        j = j + 1
     
    return new_list       


arr = [1,2,3,10,0,0]
arr1 = [4,5,6,8]

sort = merge(arr,arr1)
print(sort)

# def merge(nums1, m, nums2, n):
#     # Start from the end of both arrays
#     i, j, k = m - 1, n - 1, m + n - 1

#     # Merge in descending order
#     while i >= 0 and j >= 0:
#         if nums1[i] > nums2[j]:
#             nums1[k] = nums1[i]
#             i -= 1
#         else:
#             nums1[k] = nums2[j]
#             j -= 1
#         k -= 1
#     print(nums1)    

#     # If there are remaining elements in nums2, copy them to nums1
#     while j >= 0:
#         nums1[k] = nums2[j]
#         j -= 1
#         k -= 1
#         print(j,k)

# # Example usage:
# nums1 = [11, 21, 31, 0, 0, 0,0]
# m = 3
# nums2 = [3, 3, 3,10]
# n = 4

# merge(nums1, m, nums2, n)
# print(nums1)

# two way merge
# def two_way_merge(arr1,arr2):
#     l1 = len(arr1)
#     l2 = len(arr2)

#     i,j = 0,0
#     new_list = []

#     while i<l1 and j<l2:
#         if arr1[i] < arr2[j]:
#             new_list.append(arr1[i])
#             i+=1
#         else:
#             new_list.append(arr2[j])
#             j+=1


#     while i< l1:
#         new_list.append(arr1[i])
#         i+=1 

#     while j< l2:
#         new_list.append(arr1[j])
#         j+=1 

#     return new_list

# nums1 = [1, 21, 31]
# nums2 = [3, 3, 3,10]
# print(two_way_merge(nums1, nums2))


# 3 way merge

# def three_way_merge(arr1,arr2,arr3):
#     l1 = len(arr1)
#     l2 = len(arr2)
#     l3 = len(arr3)

#     i,j,k = 0,0,0
#     new_list = []

#     while i<l1 and j<l2 and k<l3:
#         if arr1[i] < arr2[j]:
#             new_list.append(arr1[i])
#             i+=1

#         elif arr1[i] < arr2[k]:
#             new_list.append(arr2[k])
#             k+=1

#         else:
#             new_list.append(arr2[j])
#             j+=1

#     while i< l1:
#         new_list.append(arr1[i])
#         i+=1 

#     while j< l2:
#         new_list.append(arr1[j])
#         j+=1 
#     while k< l3:
#         new_list.append(arr1[k])
#         k+=1 

#     return new_list

# nums1 = [1, 21, 31]
# nums2 = [3, 3, 3,10]
# nums3 = [3, 3, 3,10]
# print(three_way_merge(nums1, nums2,nums3))

           
# def three_way_merge(arr1, arr2, arr3):
#     l1, l2, l3 = len(arr1), len(arr2), len(arr3)
#     i, j, k = 0, 0, 0
#     new_list = []

#     while i < l1 and j < l2 and k < l3:
#         if arr1[i] < arr2[j] and arr1[i] < arr3[k]:
#             new_list.append(arr1[i])
#             i += 1
#         elif arr2[j] < arr1[i] and arr2[j] < arr3[k]:
#             new_list.append(arr2[j])
#             j += 1
#         else:
#             new_list.append(arr3[k])
#             k += 1

#     print(new_list)        

#     while i < l1:
#         new_list.append(arr1[i])
#         i += 1

#     while j < l2:
#         new_list.append(arr2[j])
#         j += 1

#     while k < l3:
#         new_list.append(arr3[k])
#         k += 1

#     return new_list

# nums1 = [1, 21, 31]
# nums2 = [7, 6, 8]
# nums3 = [2,3,4]
# print(three_way_merge(nums1, nums2, nums3))



# Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
# Output: [1,2,2,3,5,6]
# Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
# The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.


def merge(nums1, m, nums2, n):
    i = m - 1
    j= n - 1
    k = m + n -1

    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            # print(nums1[k])
            i -= 1
            # k-=1

        else:
            nums1[k] = nums2[j]
            # print(nums1[k])
            j -= 1
                
        print(nums1[k])
        k-=1
    


nums1 = [10, 22, 33, 0, 0, 0] 
m = 3 
nums2 = [1, 1, 6] 
n = 3
merge(nums1, m, nums2, n)
print(nums1)

