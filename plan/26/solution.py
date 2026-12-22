# Longest consecutive run | Automated practice (built-in Python solver)
# Return the length of the longest run of consecutive integers in the list.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def longest_consecutive(nums):
    """Extend only from values that have no predecessor."""
    seen, best = set(nums), 0
    for x in seen:
        if x - 1 not in seen:
            y = x + 1
            while y in seen:
                y += 1
            best = max(best, y - x)
    return best

if __name__ == '__main__':
    cases = [
        ([[100, 4, 200, 1, 3, 2]], 4),
        ([[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], 9),
        ([[]], 0),
    ]
    for args, expected in cases:
        result = longest_consecutive(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
