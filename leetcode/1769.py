def minOperations(boxes):
    """
    :type boxes: str
    :rtype: List[int]
    """
    res = [0] * len(boxes)

    balls, moves = 0,0

    for i in range(len(boxes)):
        res[i] =  moves + balls
        moves = moves + balls
        balls += int(boxes[i])

    print(res)    

    balls, moves = 0,0
    for i in reversed(range(len(boxes))):
        res[i] += moves + balls
        moves = moves + balls
        balls += int(boxes[i])

    return res

boxes = "001011"

print(minOperations(boxes))