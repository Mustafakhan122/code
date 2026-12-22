# Identify majority vote | Automated practice (built-in Python solver)
# Return the value appearing more than half the time.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def majority_element(nums):
    """Cancel pairs of unequal votes. The majority survives."""
    votes, candidate = 0, None
    for x in nums:
        if votes == 0:
            candidate = x
        votes += 1 if x == candidate else -1
    return candidate

if __name__ == '__main__':
    cases = [
        ([[3, 2, 3]], 3),
        ([[2, 2, 1, 1, 1, 2, 2]], 2),
        ([[1]], 1),
    ]
    for args, expected in cases:
        result = majority_element(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
