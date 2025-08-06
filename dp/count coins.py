def coinChange(coins, amount):
    """
    :type coins: List[int]
    :type amount: int
    :rtype: int
    """

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1,amount+1):
        for c in coins:
            if i - c >=0:
                dp[i] = min(dp[i], dp[i - c]+ 1)
        print(dp[i] )

    return dp[amount] if dp[amount] != float('inf') else -1          

coins = [1,2,5]
amount = 11    

print(coinChange(coins,amount))