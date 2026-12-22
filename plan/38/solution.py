# Check nested brackets | Automated practice (built-in Python solver)
# Return whether a string of round, square and curly brackets is correctly nested.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def is_valid(s):
    """The most recent open bracket must close first."""
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

if __name__ == '__main__':
    cases = [
        (['()[]{}'], True),
        (['(]'], False),
        (['([)]'], False),
        (['{[]}'], True),
        (['('], False),
        ([']'], False),
    ]
    for args, expected in cases:
        result = is_valid(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
