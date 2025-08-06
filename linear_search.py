# def linear_search(list,target):
#     for i in range(0,len(list)):
#         if list[i] == target:
#             return print('target found',list[i])
#     return None
    

# l = [1,2,3,4,5]
# target = 2
# linear_search(l,target)    


# a = int(input('enter number to check even or odd\n'))
# if a & 1:
#     print('odd')
# else:
#     print('even')

# num = 101201
# tem = num
# revrese = 0

# while num>0:
#     value = num%10
#     revrese = revrese*10 + value
#     num = num//10
# print(revrese)    

# x = 121
# b = str(x)
# c = b[::-1]
# print(c)

# print(113//10)
# print(11%10)
# print(11//10)
# print(1%10)
# print(1//10)

# num = 5
# start = 0
# x = 1
# while num>0:
#     print(start)
#     start = start+x
#     x = start//10
#     num= num-1

    
# num = 10
# start = 0
# x = 1

# while num > 0:
#     print(start)
#     tem = start
#     start = x
#     x = tem + x
#     num = num - 1

# num = 10  # Set the number of Fibonacci numbers to generate
# a, b = 0, 1  # Initialize the first two numbers in the sequence

# while num > 0:
#     print(a)
#     a, b = b, a + b  # Update the values for the next iteration
#     num -= 1


def missingRolls(rolls, mean, n):
    """
    :type rolls: List[int]
    :type mean: int
    :type n: int
    :rtype: List[int]
    """
    m = len(rolls)
    total_sum = mean * (m + n)
    print(total_sum)
    missing_number = total_sum - sum(rolls)
    print(missing_number)
    result = []

    if missing_number < n:
        return []
    min_count = 0
    while n:
        min_count = min(6,missing_number-n+1)
        result.append(min_count)
        missing_number -= min_count
        n = n-1
    return result 

rolls = [1,5,6]
mean = 3
n = 4
print(missingRolls(rolls,mean,n))