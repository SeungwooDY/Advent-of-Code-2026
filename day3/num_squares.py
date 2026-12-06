from collections import defaultdict

def num_squares(file_name):

    res = 0

    with open(file_name, "r") as f:
        # format into 2D grid
        grid = [list(line.strip()) for line in f]

    m, n = len(grid), len(grid[0])

    # brute force with square of (size x size)
    for size in range(1, min(m, n)):
        for r in range(n - size):
            for c in range(n - size):
                if grid[r][c] == '#' and grid[r + size][c] == '#' and grid[r][c + size] == '#' and grid[r + size][c + size] == '#':
                    res += 1

    return res

print(num_squares("test_input.txt"))
