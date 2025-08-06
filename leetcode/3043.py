def longestCommonPrefix(arr1, arr2):
    """
    :type arr1: List[int]
    :type arr2: List[int]
    :rtype: int
    """
    if len(arr1) > len(arr2):
        arr1,arr2 = arr1,arr2

    prefix_set = set()

    for n in arr1:
        while n and n not in prefix_set:
            prefix_set.add(n)
            n = n // 10

    res = 0
    for n in arr2:
        print(n)
        while n:
            if n in prefix_set:
                res = max(res,len(str(n)))
            n = n//10

    return res               

arr1 = [1,10,100]
arr2 = [1000]
print(longestCommonPrefix(arr1,arr2))