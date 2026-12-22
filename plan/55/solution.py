# Number Of Islands | Automated practice (built-in Python solver)
# grid is a list of strings of 1 (land) and 0 (water). Count 4-connected islands.
# AI-prepared practice solution. Local examples are included. No LeetCode submission.

def num_islands(grid):
    """Visit each four-connected component once using a stack."""
    land = {(i, j) for i, row in enumerate(grid) for j, ch in enumerate(row) if ch == '1'}
    count = 0
    while land:
        count += 1
        stack = [land.pop()]
        while stack:
            i, j = stack.pop()
            for p in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if p in land:
                    land.remove(p)
                    stack.append(p)
    return count

if __name__ == '__main__':
    cases = [
        ([['11000', '11000', '00100', '00011']], 3),
        ([['0']], 0),
        ([['101', '010']], 3),
        ([['10', '01']], 2),
    ]
    for args, expected in cases:
        result = num_islands(*args)
        if type(result) is not type(expected) or result != expected:
            raise AssertionError((args, result, expected))
    print('Passed', len(cases), 'cases')
