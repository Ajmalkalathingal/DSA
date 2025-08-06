def merge_sort(arr, l, h):
    if l<h:
        mid = (l+h) //2
        left_side = merge_sort(arr,l,mid)
        right_side = merge_sort(arr,mid+1,h)
        return merge(left_side,right_side)
    else:
        print(arr[l:h+1])
        return arr[l:h+1]

def merge(left,right):
    l = 0
    r = 0
    result = []

    while l < len(left) and r < len(right):
        if left[l]<right[r]:
            result.append(left[l])
            l+=1
        else:
            result.append(right[r])
            r+=1

    while l<len(left):
        result.append(left[l])
        l+=1 

    while r<len(right):
        result.append(right[r])
        r+=1  

    return result          



# Example usage
arr = [38, 27, 43, 3, 9, 82, 10]
l = 0
h = len(arr) - 1
sorted_arr = merge_sort(arr, l, h)
print(sorted_arr)


def search(arr,key):
    low, heigh = 0, len(arr) - 1

    while low <= heigh:
        mid = (low + heigh) // 2


        if key == arr[mid]:
            return mid
        elif key > arr[mid]:
            low = mid + 1
        else:
            heigh = mid - 1

        
    return -1

ar = [1, 2, 3, 4, 5]
n = 2
result = search(ar, n)
print(result)

# def search(arr, key):
#     low, high = 0, len(arr) - 1

#     while low <= high:
#         mid = (low + high) // 2

#         if key == arr[mid]:
#             return mid
#         elif key > arr[mid]:
#             low = mid + 1
#         else:
#             high = mid - 1

#     return -1  # Return -1 if the key is not found

# # Example usage
# ar = [1, 2, 3, 4, 5]
# n = 2
# result = search(ar, n)
# print(result)
