from collections import deque
def slidingPuzzle(board):
    """
    :type board: List[List[int]]
    :rtype: int
    """
    dir = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]
    b = "".join([str(i) for row in board for i in row])
    print(b)
    q = deque([( b.index('0'),b ,0)])
    visited = set()
    visited.add(b)
    print(visited)

    while q:
        i,b,length = q.popleft()

        if b == "123450":
            return length
        
        board_list = list(b)
        for j in dir[i]:
           new_board = board_list.copy()
           new_board[i],new_board[j] = board_list[j],board_list[i]
           new_board = "".join(new_board)
           print(new_board)

           if new_board not in visited:
               q.append((j, new_board, length+1))
               visited.add(new_board)
    return -1           

board = [[1,2,3],[4,0,5]]
print(slidingPuzzle(board))