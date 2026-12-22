# Choose two container walls | Automated practice (built-in Python solver)
# Given line heights, maximize distance times the shorter height over all pairs.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def max_area(heights):
    """Moving only the taller endpoint cannot improve the current area."""
    low, high, best = 0, len(heights) - 1, 0
    while low < high:
        best = max(best, (high - low) * min(heights[low], heights[high]))
        if heights[low] < heights[high]:
            low += 1
        else:
            high -= 1
    return best

if __name__ == '__main__':
    cases = [
        ([[1, 8, 6, 2, 5, 4, 8, 3, 7]], 49),
        ([[1, 1]], 1),
        ([[4, 3, 2, 1, 4]], 16),
    ]
    for args, expected in cases:
        result = max_area(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
