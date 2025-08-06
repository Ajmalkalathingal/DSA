def binary_search(arr,key):
    low = 0
    heigh = len(arr)-1

    while low<=heigh:
        mid = (low + heigh)//2

        if key == arr[mid]:
            return arr[mid]
            
        if key > arr[mid]:
            low = mid + 1

        else:
            heigh = mid - 1

    return -1  

ar = [1, 2, 3, 4, 5]
n = 2

result = binary_search(ar, n)

if result != -1:
    print(f"Element {n} found at index {result}")
else:
    print(f"Element {n} not found")



def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
    else:
        return -1   

ar = [1, 2, 3, 4, 5]
n = 22

result = linear_search(ar, n)

if result != -1:
    print(f"Element {n} found at index {result}")
else:
    print(f"Element {n} not found")


def binary_search_r(arr, key, low, high):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            return binary_search_r(arr, key,mid + 1, high)
                                            
        else:
            return binary_search_r(arr, key,low, mid - 1)
                                                
    else:
        return -1

# Example usage
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
key = 3

result = binary_search_r(arr, key, 0, len(arr) - 1)

if result != -1:
    print(f"Element {key} found at index {result}")
else:
    print(f"Element {key} not found")

    
    