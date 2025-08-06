# 2516. Take K of Each Character From Left and Right

def takeCharacters( s, k):
    """
    :type s: str
    :type k: int
    :rtype: int
    """

    count = [0,0,0]

    for c in s:
        count[ord(c) - ord('a')] +=1

    if min(count) < k:
        return -1
    print(count,'ggg')
    l = 0
    res = float('inf')
    "aabaaaacaabc"
    for r in range(len(s)):
        count[ord(s[r]) - ord('a')] -=1
        

        while min(count) < k:
            count[ord(s[l]) - ord('a')] +=1
            l+=1 
            print(count,'kkkkk')
                   
        res = min(res, len(s) - (r-l+1))

    return res            


s = "aabaaaacaabc"
k = 2
print(takeCharacters(s,k))