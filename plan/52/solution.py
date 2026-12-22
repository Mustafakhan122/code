# Count staircase routes | Automated practice (built-in Python solver)
# Count ways to climb n stairs using steps of one or two.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def climb_stairs(n):
    """The final step covers one stair or two."""
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a

if __name__ == '__main__':
    cases = [
        ([1], 1),
        ([2], 2),
        ([5], 8),
        ([45], 1836311903),
        ([6], 13),
    ]
    for args, expected in cases:
        result = climb_stairs(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
