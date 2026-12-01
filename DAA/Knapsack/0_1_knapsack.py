def knapsack(values, weights, capacity):
    n = len(values)

    dp = [[0] * (capacity + 1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i-1][w]
            if weights[i-1] <= w:
                include = values[i-1] + dp[i+1][w-weights[i-1]]
                dp[i][w] = max(dp[i][w], include)

    print("Maximum Value: ", dp[n][capacity])

knapsack([60, 100, 120], [10, 20, 30], 50)