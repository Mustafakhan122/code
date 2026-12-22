# Find a missing label | Automated practice (built-in Python solver)
# Given n distinct labels in 0 through n, return the missing label.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def missing_number(nums):
    """Subtract the actual sum from the full arithmetic series."""
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

if __name__ == '__main__':
    cases = [
        ([[3, 0, 1]], 2),
        ([[0, 1]], 2),
        ([[0]], 1),
    ]
    for args, expected in cases:
        result = missing_number(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
