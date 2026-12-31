# Longest distinct-character segment | Automated practice (built-in Python solver)
# Return the length of the longest contiguous substring with no duplicate characters.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def length_of_longest_substring(s):
    """Advance the window start past the last duplicate inside the window."""
    start = best = 0
    last = {}
    for i, ch in enumerate(s):
        start = max(start, last.get(ch, -1) + 1)
        last[ch] = i
        best = max(best, i - start + 1)
    return best

if __name__ == '__main__':
    cases = [
        (['abcabcbb'], 3),
        (['bbbbb'], 1),
        (['pwwkew'], 3),
        ([''], 0),
        (['abba'], 2),
    ]
    for args, expected in cases:
        result = length_of_longest_substring(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
