# Coin Change | Automated practice (built-in Python solver)
# Given a list of positive coin values and a nonnegative target, return the fewest coins that sum to the target. Reuse is allowed. Return -1 if impossible.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def coin_change(coins, amount):
    """Try every possible final coin for each smaller target."""
    dp = [0] + [amount + 1] * amount
    for i in range(1, amount + 1):
        for c in coins:
            if c <= i:
                dp[i] = min(dp[i], dp[i - c] + 1)
    return dp[amount] if dp[amount] <= amount else -1

if __name__ == '__main__':
    cases = [
        ([[1, 2, 5], 11], 3),
        ([[2], 3], -1),
        ([[1], 0], 0),
        ([[186, 419, 83, 408], 6249], 20),
    ]
    for args, expected in cases:
        result = coin_change(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
