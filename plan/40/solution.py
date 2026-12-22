# Find repeated values | Automated practice (built-in Python solver)
# Return whether a list contains any repeated value.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def contains_duplicate(nums):
    """Compare the size of the list with its set of distinct values."""
    return len(set(nums)) < len(nums)

if __name__ == '__main__':
    cases = [
        ([[1, 2, 3, 1]], True),
        ([[1, 2, 3]], False),
        ([[]], False),
    ]
    for args, expected in cases:
        result = contains_duplicate(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
