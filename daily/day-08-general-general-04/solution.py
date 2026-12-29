# Multiply values except current | Automated practice (built-in Python solver)
# Return the product of all other elements for every index without division.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def product_except_self(nums):
    """Combine the products to the left and right of each index."""
    values = [1] * len(nums)
    left = right = 1
    for i, x in enumerate(nums):
        values[i] = left
        left *= x
    for i in reversed(range(len(nums))):
        values[i] *= right
        right *= nums[i]
    return values

if __name__ == '__main__':
    cases = [
        ([[1, 2, 3, 4]], [24, 12, 8, 6]),
        ([[-1, 1, 0, -3, 3]], [0, 0, 9, 0, 0]),
        ([[0, 0]], [0, 0]),
        ([[0, 2, 3]], [6, 0, 0]),
    ]
    for args, expected in cases:
        result = product_except_self(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
