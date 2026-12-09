test_grid = """#######
#######
#######
#######
#######
#######
#######""".splitlines()

# row_0 + offset_row, col_0 + offset_col
# row_0 + offset_row + offset_col, col_0 + offset_col - offset_row
# row_0 + offset_col, col_0 - offset_row


def is_start_of_square(row: int, col: int, grid: list[str]) -> int:
    # row, col referenced
    if grid[row][col] != '#':
        return 0
    col_len = len(grid[row])
    row_len = len(grid)
    squares = 0
    for offset_col in range(1, col_len - col):
        for offset_row in range(0, row_len - row):
            if col + offset_col < col_len and row + offset_row + offset_col < row_len and col - offset_row >= 0:
                if grid[row + offset_row][col + offset_col] == '#' and grid[row + offset_row + offset_col][col + offset_col - offset_row] == '#' and grid[row + offset_col][col - offset_row] == '#':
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