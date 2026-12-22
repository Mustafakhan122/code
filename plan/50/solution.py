# Best contiguous score | Automated practice (built-in Python solver)
# Return the largest sum of a nonempty contiguous subarray.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def max_sub_array(nums):
    """At each index choose between restarting and extending the previous sum."""
    ending = best = nums[0]
    for x in nums[1:]:
        ending = max(x, ending + x)
        best = max(best, ending)
    return best

if __name__ == '__main__':
    cases = [
        ([[-2, 1, -3, 4, -1, 2, 1, -5, 4]], 6),
        ([[1]], 1),
        ([[-3, -1, -2]], -1),
    ]
    for args, expected in cases:
        result = max_sub_array(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
