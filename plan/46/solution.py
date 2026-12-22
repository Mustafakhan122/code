# Clean-text palindrome | Automated practice (built-in Python solver)
# Return whether a string reads the same backwards after ignoring case and non-alphanumeric characters.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def is_palindrome(s):
    """Normalize before comparing with the reversed sequence."""
    letters = [c.lower() for c in s if c.isalnum()]
    return letters == letters[::-1]

if __name__ == '__main__':
    cases = [
        (['A man, a plan, a canal: Panama'], True),
        (['race a car'], False),
        ([' '], True),
        (['0P'], False),
    ]
    for args, expected in cases:
        result = is_palindrome(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
