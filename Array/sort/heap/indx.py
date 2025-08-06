# # Python program for implementation of heap Sort

# # To heapify subtree rooted at index i.
# # n is size of heap


# def heapify(arr, N, i):
# 	largest = i # Initialize largest as root
# 	l = 2 * i + 1	 # left = 2*i + 1
# 	r = 2 * i + 2	 # right = 2*i + 2

# 	# See if left child of root exists and is
# 	# greater than root
# 	if l < N and arr[largest] < arr[l]:
# 		largest = l

# 	# See if right child of root exists and is
# 	# greater than root
# 	if r < N and arr[largest] < arr[r]:
# 		largest = r

# 	# Change root, if needed
# 	if largest != i:
# 		arr[i], arr[largest] = arr[largest], arr[i] # swap

# 		# Heapify the root.
# 		heapify(arr, N, largest)

# # The main function to sort an array of given size


# def heapSort(arr):
# 	N = len(arr)

# 	# Build a maxheap.
# 	for i in range(N//2 - 1, -1, -1):
# 		heapify(arr, N, i)

# 	# One by one extract elements
# 	for i in range(N-1, 0, -1):
# 		arr[i], arr[0] = arr[0], arr[i] # swap
# 		heapify(arr, i, 0)


# # Driver's code
# if __name__ == '__main__':
# 	arr = [12, 11, 13, 5, 6, 7]

# 	# Function call
# 	heapSort(arr)
# 	N = len(arr)

# 	print("Sorted array is")
# 	for i in range(N):
# 		print("%d" % arr[i], end=" ")
# # This code is contributed by Mohit Kumra


def heap_sort(nums):
    def heapify(nums, n, i):# i = parent
        largest = i
        left = 2 * i + 1
        print(left,'left')
        right = 2 * i + 2
        print(right)
        if left < n and nums[left] > nums[largest]:
            largest = left

        if right < n and nums[right] > nums[largest]:
            largest = right
        
        if largest != i:
            nums[i], nums[largest] = nums[largest], nums[i]
            heapify(nums, n, largest)
        print(nums)

    n=len(nums)
    # print(nums,'nums') 
     
    for i in range(len(nums) // 2 - 1, -1, -1):
        heapify(nums, n, i)
    # print(nums)

    for i in range(len(nums) - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        # print(nums[i],nums[0])
        heapify(nums, i, 0)
        # print(nums)

# Example usage:
nums = [3, 1, 4, 1]
heap_sort(nums)
print("Sorted array:", nums)

