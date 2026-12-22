# Count grid paths | Automated practice (built-in Python solver)
# Count paths through an m by n grid moving only down or right.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def unique_paths(m, n):
    """Each path is a choice of positions for the downward moves."""
    from math import comb
    return comb(m + n - 2, m - 1)

if __name__ == '__main__':
    cases = [
        ([3, 7], 28),
        ([3, 2], 3),
        ([1, 1], 1),
    ]
    for args, expected in cases:
        result = unique_paths(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
