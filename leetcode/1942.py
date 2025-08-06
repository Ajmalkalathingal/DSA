import heapq
def smallestChair(times, targetFriend):
    """
    :type times: List[List[int]]
    :type targetFriend: int
    :rtype: int
    """
    times = [(t[0],t[1],i) for i ,t in enumerate(times)]
    times.sort()

    used_chair = []
    available_chair = [i for i in range(len(times))] 

    for s,e,i  in times:
        while used_chair and used_chair[0][0]<=s:
            end,chair = heapq.heappop(used_chair)
            heapq.heappush(available_chair, chair)

        chair = heapq.heappop(available_chair)
        heapq.heappush(used_chair,(e,chair))

        if i == targetFriend:
            return chair  


times = [[1,4],[2,3],[4,6]]
targetFriend  = 1

print(smallestChair(times,targetFriend  ))
