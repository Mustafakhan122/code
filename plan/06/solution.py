# Move zeros to the end | Automated practice (built-in Python solver)
# Return a list with all zeros after nonzeros, preserving the order of nonzeros.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def move_zeroes(nums):
    """Copy the nonzero elements in order, then pad with zeros."""
    values = [x for x in nums if x != 0]
    return values + [0] * (len(nums) - len(values))

if __name__ == '__main__':
    cases = [
        ([[0, 1, 0, 3, 12]], [1, 3, 12, 0, 0]),
        ([[0]], [0]),
        ([[1, 2]], [1, 2]),
    ]
    for args, expected in cases:
        result = move_zeroes(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
