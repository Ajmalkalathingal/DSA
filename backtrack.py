# def pemutation(num):

#     val = set()
#     res = []

#     def backtrack(res, data):
#         # print(data)
#         if len(data) == len(num):
#             res.append(data[:])
#             return

#         for i in range(len(num)):
    
#             if i not in val:
#                 val.add(i)
#                 print(i,'add and val ', val)
#                 backtrack(res, data + [num[i]])
#                 print(i,'remove and val ',val)

#                 # print(f'befor remove val {val} data {data} and res {res}')
#                 val.remove(i)
#                 # print(f'after remove val {val} data {data} and res {res}')

#     backtrack(res,[])
#     return res

# num = [1,2,3]
# print(pemutation(num))




# def solution(num):
#     setarr = {s for s in num}

#     def backtrack(i,current):
#         if i == len(num[0]):
#             res = "".join(current)
#             return  res if res not in num else None
        
#         res = backtrack(i+1,current)
#         if res:
#             return res
        
#         current[i] = "1"
#         res = backtrack(i+1,current)
#         if res:
#             return res
        
#     return backtrack(0,["0" for s in num]) 

# num = ['00','01']   
# print(solution(num))
# from collections import Counter
# def fun(num):
#     freq = Counter(num)
#     max_lenght = 0

#     for key in freq:
#         print(f"key {key} value {freq[key]}")
#         if key + 1 in freq:
#             max_lenght = max(max_lenght, freq[key] + freq[key+1])

#     return max_lenght

# nums = [1,3,2,2,5,2,3,7]
# print(fun(nums))      


# def fuctions(n):
#     cache = {}

#     def helper(count,paste):
#         if count == n:
#             return 0
        
#         if count > 1000:
#             return 1000
        
#         if (count,paste) in cache:
#             return cache[(count,paste)]
        
#         res1 = 1 + helper(count + paste, paste)

#         res2 = 2 + helper(count + count,count)

#         cache[(count,paste)] = min(res1,res2)

#         return cache[(count,paste)]
#     if n == 1:
#         return 0
    
#     return 1 + helper(1,1)


# n = 100
# print(fuctions(n))



# def robotSim(commands, obstacles):
#     """
#     :type commands: List[int]
#     :type obstacles: List[List[int]]
#     :rtype: int
#     """
#     diractions = [[0,1], [1,0], [0,-1], [-1,0]]
#     x,y = 0,0
#     d = 0
#     result = 0

#     dct = {tuple(o) for o in obstacles}

#     for c in commands:
#         if c == -1:
#             d = (d+1) % 4

#         elif c == -2:
#             d = (d-1) % 4

#         else:
#             dx,dy = diractions[d]
#             for _ in range(c):
#                 if (x + dx, y + dy) in dct:
#                     break
#                 else:
#                     x,y = x+dx, y+dy

#         result = max(result,(x**2) + (y**2))

#     return result           

# commands = [4,-1,4,-2,4]
# obstacles = [[2,4]]

# print(robotSim(commands,obstacles))



print(db)

print(db)