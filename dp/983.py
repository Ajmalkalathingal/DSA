def mincostTickets( days, costs):
    db ={}

    def dfs(i):
        if i == len(days):
            return 0

        if i in db:
            return db[i]
        
        res = float('inf')

        j = i
        for cost, duratiion in zip(costs, [1,7,30]):
            while j < len(days) and  days[j] < days[i] + duratiion:
                j+=1
            print(res)
            res = min(res,cost + dfs(j))
            db[j] = res

        print(db)
        return res
    return dfs(0)         

days = [1,2,3,4,5,6,7,8,9,10,30,31]
costs = [2,7,15]
print(mincostTickets(days,costs))