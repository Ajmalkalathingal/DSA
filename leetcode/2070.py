def maximumBeauty(items, queries):
    """
    :type items: List[List[int]]
    :type queries: List[int]
    :rtype: List[int]
    """
    items.sort()
    print(items,'items')
    queries = sorted([(q,i) for i,q in enumerate(queries)])
    print(queries,"queires")

    max_beauty = 0
    res = [0] * len(queries)
    j = 0

    for q,i in queries:
        while j < len(items) and items[j][0] <= q:
            max_beauty = max(max_beauty, items[j][1])
            j+=1
        res[i] = max_beauty

    return res    


items = [[1,2],[3,2],[2,4],[5,6],[3,5]]
queries = [1,2,3,4,5,6]

print(maximumBeauty(items,queries))
