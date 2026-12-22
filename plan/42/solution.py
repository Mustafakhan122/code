# Compare letter inventories | Automated practice (built-in Python solver)
# Return whether two strings contain the same characters with equal counts.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def is_anagram(s, t):
    """Equal character counts are sufficient, regardless of order."""
    from collections import Counter
    return Counter(s) == Counter(t)

if __name__ == '__main__':
    cases = [
        (['anagram', 'nagaram'], True),
        (['rat', 'car'], False),
        (['a', 'aa'], False),
    ]
    for args, expected in cases:
        result = is_anagram(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
