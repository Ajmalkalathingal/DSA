def maxUniqueSplit( s):
    """
    :type s: str
    :rtype: int
    """

    def dfs(start,curr):

        if start == len(s):
            return 0
        
        max_num = 0

        for end in range(start,len(s)):
            sub = s[start:end+1]

            if sub in curr:
                continue
            curr.add(sub)
            max_num = max(max_num, 1+ dfs(end + 1, curr))
            # curr.remove(sub)
        return max_num    

    return dfs(0,set())         

s = "wwwzfvedwfvhsww"
print(maxUniqueSplit(s))    