def generateParenthesis(n):
    """
    :type n: int
    :rtype: List[str]
    """
    stack = []
    res = []

    def backtrack(closeN,openN):
        if closeN == openN == n:
            return res.append(" ".join(stack))

        if openN < n:
            stack.append('(')
            backtrack(closeN,openN+1)
            stack.pop()

        if closeN < openN:
            stack.append(')')
            backtrack(closeN+1,openN)
            stack.pop()

    backtrack(0,0)
    return res

n = 3
print(generateParenthesis(n))