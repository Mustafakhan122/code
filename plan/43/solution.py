# House Robber | Automated practice (built-in Python solver)
# Given a row of nonnegative numbers, return the maximum sum from a subset of nonadjacent positions.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def rob(nums):
    """Compare skipping this house with taking it and skipping its neighbor."""
    earlier = best = 0
    for x in nums:
        earlier, best = best, max(best, earlier + x)
    return best

if __name__ == '__main__':
    cases = [
        ([[1, 2, 3, 1]], 4),
        ([[2, 7, 9, 3, 1]], 12),
        ([[5]], 5),
        ([[2, 1, 1, 2]], 4),
    ]
    for args, expected in cases:
        result = rob(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
