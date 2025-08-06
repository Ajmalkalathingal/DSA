
word = "aabbccddeeffgghhiiiiii"
count = [0] * 26

for c in word:
    count[(ord(c) - ord('a'))] += 1

count.sort(reverse=True)    
print(count)

res = 0
d = 0

for i in count:
    # res += i
    res += i * ( 1 + d // 8)
    d+=1

print(res)
print(2 * ( 1 + 8 // 8))   
