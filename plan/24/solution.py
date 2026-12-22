# Most frequent values | Automated practice (built-in Python solver)
# Return the k most frequent values in ascending order. The selected set is unique.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def top_k_frequent(nums, k):
    """Select by frequency and order the selected values for comparison."""
    from collections import Counter
    return sorted(x for x, count in Counter(nums).most_common(k))

if __name__ == '__main__':
    cases = [
        ([[1, 1, 1, 2, 2, 3], 2], [1, 2]),
        ([[1], 1], [1]),
        ([[4, 4, -1], 1], [4]),
    ]
    for args, expected in cases:
        result = top_k_frequent(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
