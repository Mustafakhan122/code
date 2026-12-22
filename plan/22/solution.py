# Find the kth highest score | Automated practice (built-in Python solver)
# Return the kth largest integer in a nonempty list.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def find_kth_largest(nums, k):
    """Keep the k largest elements in a min-heap."""
    import heapq
    return heapq.nlargest(k, nums)[-1]

if __name__ == '__main__':
    cases = [
        ([[3, 2, 1, 5, 6, 4], 2], 5),
        ([[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], 4),
        ([[1], 1], 1),
    ]
    for args, expected in cases:
        result = find_kth_largest(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
