# Increment a digit sequence | Automated practice (built-in Python solver)
# Add one to a nonnegative integer represented by a list of digits.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def plus_one(digits):
    """Carry from right to left through the trailing nines."""
    result = digits.copy()
    for i in range(len(result) - 1, -1, -1):
        if result[i] < 9:
            result[i] += 1
            return result
        result[i] = 0
    return [1] + result

if __name__ == '__main__':
    cases = [
        ([[1, 2, 3]], [1, 2, 4]),
        ([[9]], [1, 0]),
        ([[9, 9]], [1, 0, 0]),
        ([[0]], [1]),
    ]
    for args, expected in cases:
        result = plus_one(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
