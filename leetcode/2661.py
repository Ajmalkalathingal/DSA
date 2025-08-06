
'''
2661. First Completely Painted Row or Column

You are given a 0-indexed integer array arr, and an m x n integer matrix mat. arr and mat both contain all the integers in the range [1, m * n].

Go through each index i in arr starting from index 0 and paint the cell in mat containing the integer arr[i].

Return the smallest index i at which either a row or a column will be completely painted in mat.


Input: arr = [1,3,4,2], mat = [[1,4],[2,3]]
Output: 2
Explanation: The moves are shown in order, and both the first row and second column of the matrix become fully painted at arr[2].
'''

def firstCompleteIndex(arr, mat):
    """
    :type arr: List[int]
    :type mat: List[List[int]]
    :rtype: int
    """

    # 1 4
    # 2 3

    row = len(mat)
    col = len(mat[0])

    mat_dict = {}

    for r in range(row):
        for c in range(col):
            mat_dict[mat[r][c]] = (r,c)
    # key index value : value position

    rows = [0] * row
    column = [0] * col
    print(mat_dict)
    for i in range(len(arr)):
        r,c = mat_dict[arr[i]]

        rows[r] += 1 
        column[c] += 1
        print(rows , column)

        if rows[r] == col or column[c] == row:
            # make it opposit like rows[r] == col
            return i



arr = [1,3,4,2]
mat = [[1,4],[2,3]] 

# 4 3 5
# 1 2 6 

print(firstCompleteIndex(arr,mat)) 