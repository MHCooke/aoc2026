test_grid = """#####
#####
#####
#####
#####""".splitlines()

def is_start_of_square(row: int, col: int, grid: list[str]) -> int:
    # row, col referenced
    if grid[row][col] != '#':
        return 0
    col_len = len(grid[row])
    squares = 0
    for offset in range(1, col_len - col):
        if col + offset < col_len and row + offset < len(grid):
            if grid[row][col + offset] == '#' and grid[row + offset][col] == '#' and grid[row + offset][col + offset] == '#':
                squares += 1

    return squares

def run(grid: list[str]) -> int:
    squares = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            squares += is_start_of_square(row, col, grid)
    return squares

# print(run(test_grid))

with open('input.txt') as f:
    input_grid = f.read()

print(run(input_grid.splitlines()))