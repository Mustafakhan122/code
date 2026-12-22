# Days until warmer | Automated practice (built-in Python solver)
# For every temperature, count days until a strictly warmer temperature or use zero.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def daily_temperatures(values):
    """Keep the unresolved days in decreasing temperature order."""
    result, stack = [0] * len(values), []
    for i, temp in enumerate(values):
        while stack and values[stack[-1]] < temp:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result

if __name__ == '__main__':
    cases = [
        ([[73, 74, 75, 71, 69, 72, 76, 73]], [1, 1, 4, 2, 1, 1, 0, 0]),
        ([[30, 40, 50]], [1, 1, 0]),
        ([[30, 30]], [0, 0]),
    ]
    for args, expected in cases:
        result = daily_temperatures(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
