# Locate a sorted record | Automated practice (built-in Python solver)
# Return the index of a target in a sorted list of distinct integers, or -1.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def search(nums, target):
    """Maintain a half-open interval that could still contain the target."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return -1

if __name__ == '__main__':
    cases = [
        ([[-1, 0, 3, 5, 9, 12], 9], 4),
        ([[-1, 0, 3], 2], -1),
        ([[5], 5], 0),
    ]
    for args, expected in cases:
        result = search(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
