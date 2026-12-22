# Find a shared starting prefix | Automated practice (built-in Python solver)
# Return the longest common prefix of a nonempty list of strings.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def longest_common_prefix(words):
    """Compare the first and last strings in lexicographic order."""
    first, last = min(words), max(words)
    for i, (a, b) in enumerate(zip(first, last)):
        if a != b:
            return first[:i]
    return first

if __name__ == '__main__':
    cases = [
        ([['flower', 'flow', 'flight']], 'fl'),
        ([['dog', 'car']], ''),
        ([['a']], 'a'),
        ([['', 'b']], ''),
    ]
    for args, expected in cases:
        result = longest_common_prefix(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
