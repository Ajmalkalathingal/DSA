def findDifferentBinaryString(nums):
    """
    :type nums: List[str]
    :rtype: str
    """
    hash_set = {s for s in nums}
    def backtrack(i, cur):
        print(cur)
        if i == len(nums):
            res = "".join(cur[:])
            print(res)
            return None if res in nums else res
        
        s1 = backtrack(i+1 , cur)
        if s1:
            return s1
        
        cur[i] = "1"
        s2 = backtrack(i+1, cur)
        if s2:
            return s2
        

    return backtrack(0, ['0' for n in nums])       
    

nums = ["111","011","001"]
print(findDifferentBinaryString(nums))