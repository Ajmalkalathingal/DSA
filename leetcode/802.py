def eventualSafeNodes(grapgh):
    n = len(grapgh)
    safe = {}

    res = []

    def dfs(i):
        if i in safe:
            return safe[i]
        
        safe[i] = False
        [[1,2],[2,3],[5],[0],[5],[],[]]
        for j in grapgh[i]:
            print(j)
            if not dfs(j):
                return safe[i]
            
        safe[i] = True    
        return safe[i]    

    for i in range(n):
        if dfs(i):
            res.append(i)

    return res        

graph = [[1,2],[2,3],[5],[0],[5],[],[]]
print(eventualSafeNodes(graph))