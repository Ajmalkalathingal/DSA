'''
You are given a string s and an integer repeatLimit. Construct a new string repeatLimitedString using the characters of s such that no letter appears more than repeatLimit times in a row. You do not have to use all characters from s.

Return the lexicographically largest repeatLimitedString possible.

A string a is lexicographically larger than a string b if in the first position where a and b differ, string a has a letter that appears later in the alphabet than the corresponding letter in b. If the first min(a.length, b.length) characters do not differ, then the longer string is the lexicographically larger one.

 

Example 1:

Input: s = "cczazcc", repeatLimit = 3
Output: "zzcccac"
Explanation: We use all of the characters from s to construct the repeatLimitedString "zzcccac".
The letter 'a' appears at most 1 time in a row.
The letter 'c' appears at most 3 times in a row.
The letter 'z' appears at most 2 times in a row.
Hence, no letter appears more than repeatLimit times in a row and the string is a valid repeatLimitedString.
The string is the lexicographically largest repeatLimitedString possible so we return "zzcccac".
Note that the string "zzcccca" is lexicographically larger but the letter 'c' appears more than 3 times in a row, so it is not a valid repeatLimitedString.
'''
import heapq
from collections import Counter

def repeatLimitedString( s, repeatLimit):
    counter = Counter(s)
    max_heap = [(-ord(c) ,cnt) for c, cnt in counter.items()] 

    heapq.heapify(max_heap)
    res = []
    while max_heap:
        cr , cnt = heapq.heappop(max_heap)
        cur_cr = chr(-cr)
        cur_cnt = min(cnt , repeatLimit)
        res.append(cur_cr * cur_cnt)

        if cnt - cur_cnt > 0 and max_heap:
            next_cer , next_cnt = heapq.heappop(max_heap)
            nex_cher_letter = chr(-next_cer)
            res.append(nex_cher_letter)

            if next_cnt > 1 :
                heapq.heappush(max_heap, (next_cer,next_cnt - 1))

            heapq.heappush(max_heap, (cr, cnt - cur_cnt))

    return "".join(res)            
        

s = "cczazcc"
repeatLimit = 3

print(repeatLimitedString(s,repeatLimit))