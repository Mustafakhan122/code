# Best Time To Buy And Sell Stock | Automated practice (built-in Python solver)
# Given nonempty daily prices, return the maximum profit from one buy followed by one sale on a later day. Return 0 if no profit is possible.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def max_profit(prices):
    """Keep the lowest earlier price and the best sale so far."""
    best, low = 0, prices[0]
    for value in prices[1:]:
        best = max(best, value - low)
        low = min(low, value)
    return best

if __name__ == '__main__':
    cases = [
        ([[7, 1, 5, 3, 6, 4]], 5),
        ([[7, 6, 4]], 0),
        ([[1]], 0),
        ([[2, 4, 1]], 2),
    ]
    for args, expected in cases:
        result = max_profit(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
