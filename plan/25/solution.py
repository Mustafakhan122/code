# Fizz Buzz | Automated practice (built-in Python solver)
# Return strings for the integers from 1 to n, replacing multiples of 3 with Fizz, of 5 with Buzz and of both with FizzBuzz.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def fizz_buzz(n):
    """Build the two parts of the word independently."""
    result = []
    for value in range(1, n + 1):
        word = 'Fizz' if value % 3 == 0 else ''
        if value % 5 == 0:
            word += 'Buzz'
        result.append(word or str(value))
    return result

if __name__ == '__main__':
    cases = [
        ([1], ['1']),
        ([5], ['1', '2', 'Fizz', '4', 'Buzz']),
        ([15], ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']),
    ]
    for args, expected in cases:
        result = fizz_buzz(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
