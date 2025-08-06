def reverseVowels(s):
    """
    :type s: str
    :rtype: str
    """
    words = list(s)
    vowels = set('aeiou')
    r = len(s)-1
    l=0
    while l <= r:
        if l <= r and words[l] not in vowels:
            l+=1
        if l <= r and words[r] not in vowels:
            r-=1
        words[l],words[r] = words[r], words[l]   

        l+=1
        r-=1
    return "".join(words)
    
s ='leetcode'
print(reverseVowels(s))    