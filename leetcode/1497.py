def canArrange(arr, k):
    """
    :type arr: List[int]
    :type k: int
    :rtype: bool
    """
    freq = {}

    for num in range(len(arr)):
        remander = arr[num] % k 

        if remander < 0:
            remander+=k
        if remander not in freq:
            freq[remander] = 1
        else:
            freq[remander] += 1


    for key in freq.keys():
        print(freq[key])
        print( k-key)
    
        if key == 0:
            if freq[key] % 2 != 0:
                return False
        else:
            if k - key not in freq or freq[key] != freq[k - key]:
                return False
    
    return True                                    
        

arr = [1,2,3,4,5,6]
k = 7
print(canArrange(arr,k))