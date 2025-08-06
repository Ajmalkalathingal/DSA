def smallestNumber(pattern):
    """
    :type pattern: str
    :rtype: str
    """
    
    res = []
    stack = []

    for i in range(len(pattern)+1):
        stack.append(i+1)

        while stack and (len(pattern) == i or pattern[i] == 'I'):
            res.append(str(stack.pop()))
            
    return ''.join((res))  


pattern = "DDD"
print(smallestNumber(pattern))