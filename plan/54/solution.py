# Find an unpaired value | Automated practice (built-in Python solver)
# All integers occur twice except one. Return the unpaired integer.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def single_number(nums):
    """Pairs cancel under XOR."""
    result = 0
    for x in nums:
        result ^= x
    return result

if __name__ == '__main__':
    cases = [
        ([[2, 2, 1]], 1),
        ([[4, 1, 2, 1, 2]], 4),
        ([[-1]], -1),
    ]
    for args, expected in cases:
        result = single_number(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
