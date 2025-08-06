
def carFleet( target, position, speed):
    """
    :type target: int
    :type position: List[int]
    :type speed: List[int]
    :rtype: int
    """
    stack= []
    car = [[p,s]  for (p,s) in zip(position,speed) ]
    for p,s in sorted(car)[::-1]:
        stack.append( target-p /s)

        if len(stack)>=2 and stack[-1] <= stack[-2]:
            s = stack.pop()

    return len(stack)
        
target = 10
position = [6,8]
speed = [3,2]


print(carFleet(target,position,speed))