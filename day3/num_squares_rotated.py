from collections import defaultdict

def num_squares(file_name):

    res = 0

    with open(file_name, "r") as f:
        # format 2D grid
        grid = [list(line.strip()) for line in f]

    m, n = len(grid), len(grid[0])

    # brute force (size x size)
    for size in range(1, min(m, n)):
        for r in range(n - size):
            for c in range(n - size):
                for i in range(size):
                    # use i to keep track of each possible rotation: top left, bottom left, top right, bottom right
                    if (grid[r][c + i] == '#' and grid[r + size - i][c] == '#' and grid[r + i][c + size] == '#' and grid[r + size][c + size - i] == '#'):
                        res += 1

    return res

print(num_squares("input.txt"))
