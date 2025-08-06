
arr=[10,20,30,40]
target = 3

def binary_recusive(arr,target):
    midpoint = len(arr)//2

    if len(arr) == 0:
        return None

    if arr[midpoint] == target:
        return midpoint
    else:
        if arr[midpoint] < target:
            return binary_recusive(arr[midpoint+1:] , target)
        else:
            return binary_recusive(arr[:midpoint-1], target)

binary_recusive(arr,target)

result = binary_recusive(arr, target)
if result is not  None:
   print(f"Target {target} found at index {result}")
else:
   print("Target not found in the array")

