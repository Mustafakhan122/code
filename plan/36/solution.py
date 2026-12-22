# Find a pair with a given total | Automated practice (built-in Python solver)
# Given integers and a target, return indices of the two values that sum to the target. Exactly one pair exists.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def two_sum(nums, target):
    """Remember the index of each potential complement."""
    seen = {}
    for i, value in enumerate(nums):
        if target - value in seen:
            return [seen[target - value], i]
        seen[value] = i
    return []

if __name__ == '__main__':
    cases = [
        ([[2, 7, 11, 15], 9], [0, 1]),
        ([[3, 2, 4], 6], [1, 2]),
        ([[3, 3], 6], [0, 1]),
        ([[-1, -8, 5], -9], [0, 1]),
        ([[0, 0], 0], [0, 1]),
    ]
    for args, expected in cases:
        result = two_sum(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
