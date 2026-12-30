def max_profit(prices):
    lowest = prices[0]
    best = 0
    for p in prices:
        if p < lowest:
            lowest = p
        else:
            profit = p - lowest
            if profit > best:
                best = profit
    return best


print(max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit([7, 6, 4, 3, 1]))
