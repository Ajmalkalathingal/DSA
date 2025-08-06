# def find_roman_letter(num):
#     total = 0

#     roman_letter = {
#     "I": 1,
#     "V": 5,
#     "X": 10,
#     "L": 50,
#     "C": 100,
#     "D": 500,
#     "M": 1000
# }
#     for i in range(len(num)):
#         if roman_letter[[num[i]]] == num:
#             total = roman_letter[[num[i]]] + num

#         else:
#             total = roman_letter[[num[i]]] + roman_letter[[num[i+1]]] 
#     return total          


def find_roman_letter(s):
    roman = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    total = 0
    for i in range(len(s) - 1):

        if roman[s[i]] < roman[s[i+1]]:
            total -= roman[s[i]]
        else:
            total += roman[s[i]]
    return total + roman[s[-1]]

letter = 'XXXII'
print(find_roman_letter(letter))






# def find_second(arr):
#     largest = None
#     second = None

#     if len(arr)< 2:
#         return None

#     for i in arr:
#         if largest is None or i > largest:
#             second = largest
#             largest = i
#         elif second is None or i > second:
#             second = i

#     return second

# arr = [10,11,9,8]
# print(find_second(arr))            