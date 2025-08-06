# # Python3 program to find first
# # repeating element in arr[]

# # This function prints the
# # first repeating element in arr[]


# def printFirstRepeating(arr, n):

# 	# This will set k=1, if any
# 	# repeating element found
# 	k = 0

# 	# max = maximum from (all elements & n)
# 	max = n
	
#     # arr = [10, 5, 3, 4, 3, 5, 6]

# 	for i in range(n):
# 		if (max < arr[i]):
# 			max = arr[i]

# 	# Array a is for storing
# 	# 1st time occurrence of element
# 	# initialized by 0
    
# 	a = [0 for i in range(max + 1)]
# 	print(a)

# 	# Store 1 in array b
# 	# if element is duplicate
# 	# initialized by 0
# 	b = [0 for i in range(max + 1)]

# 	for i in range(n):

# 		# Duplicate element found
# 		if (a[arr[i]]):
# 			b[arr[i]] = 1
# 			k = 1
# 			print(a[arr[i]])
# 		else:

# 			# Storing 1st occurrence of arr[i]
# 			a[arr[i]] = i+1
# 			print(a[arr[i]])

# 	if (k == 0):
# 		print("No repeating element found")
# 	else:
# 		min = max + 1

# 		for i in range(max + 1):

# 			# Trace array a & find repeating
# 			# element with min index
# 			if ([i] and (min > (a[i])) and b[i]):
# 				min = a[i]
# 				print(min)
				

# 		print(arr[min-1])


# # Driver code
# arr = [10, 5, 3, 4, 3, 5, 1]
# N = len(arr)

# printFirstRepeating(arr, N)


# def longest_sub_str(str):
    
# 	left = 0
# 	max_lenght = 0
# 	char_set = set()

# 	for right in range(len(str)):
# 		if str[right] not in char_set:
# 			char_set.add(str[right])
# 			max_lenght = max(max_lenght, right - left +1)
# 			# print(right,left)

# 		else:
# 			while str[right] in char_set:
# 				print(char_set)
# 				char_set.remove(str[left])
# 				print(left,'remo')

# 				left+=1

# 	return max_lenght

# str = 'abcccd'
# print(longest_sub_str(str))			

