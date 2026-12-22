# Combine overlapping intervals | Automated practice (built-in Python solver)
# Merge overlapping or touching intervals and return them sorted.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def merge(intervals):
    """Only the final merged interval can overlap the next start."""
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(end, result[-1][1])
        else:
            result.append([start, end])
    return result

if __name__ == '__main__':
    cases = [
        ([[[1, 3], [2, 6], [8, 10], [15, 18]]], [[1, 6], [8, 10], [15, 18]]),
        ([[[1, 4], [4, 5]]], [[1, 5]]),
        ([[[1, 4], [2, 3]]], [[1, 4]]),
    ]
    for args, expected in cases:
        result = merge(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
