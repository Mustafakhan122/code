# Search In Rotated Sorted Array | Automated practice (built-in Python solver)
# nums is a rotated sorted array of distinct values. Return the index of target or -1.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def search_rotated(nums, target):
    """Find the sorted half and test whether the target lies inside it."""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        elif nums[mid] < target <= nums[hi]:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

if __name__ == '__main__':
    cases = [
        ([[4, 5, 6, 7, 0, 1, 2], 0], 4),
        ([[4, 5, 6, 7, 0, 1, 2], 3], -1),
        ([[3, 1], 1], 1),
        ([[2, 1], 1], 1),
    ]
    for args, expected in cases:
        result = search_rotated(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
