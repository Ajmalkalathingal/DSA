def numTeams(rating):
    """
    :type rating: List[int]
    :rtype: int
    """
    length = len(rating)
    asending = [[0] * 4 for _ in range(length)]
    decending = [[0] * 4 for _ in range(length)]


    for i in range(length):
        asending[i][1] = 1
        decending[i][1] = 1

    for count in range(2, 4):
        for i in range(length):
            for j in range(i+1, length):
                if rating[i] < rating[j]:
                    asending[i][count] += asending[j][count-1]
                if rating[i] > rating[j]:
                    decending[i][count] += decending[j][count-1]
    # print('asending',asending)
    # print('decending',decending)
    res =0

    for i in range(length):
        print(asending[i][3],decending[i][3])
        res += asending[i][3] + decending[i][3]

    return res    

rating = [2,5,3,4,1]
print(numTeams(rating))
