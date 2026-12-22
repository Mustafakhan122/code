# Three Sum | Automated practice (built-in Python solver)
# Return all distinct triples of values at different indices whose sum is 0. Sort each triple, then sort the list of triples. Use lists, not tuples.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def three_sum(nums):
    """Sort, fix one element and search the remainder from both ends."""
    a = sorted(nums)
    triples = []
    for i in range(len(a) - 2):
        if i and a[i] == a[i - 1]:
            continue
        lo, hi = i + 1, len(a) - 1
        while lo < hi:
            total = a[i] + a[lo] + a[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                triples.append([a[i], a[lo], a[hi]])
                lo += 1
                hi -= 1
                while lo < hi and a[lo] == a[lo - 1]:
                    lo += 1
    return triples

if __name__ == '__main__':
    cases = [
        ([[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]),
        ([[0, 1, 1]], []),
        ([[0, 0, 0, 0]], [[0, 0, 0]]),
    ]
    for args, expected in cases:
        result = three_sum(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
