def print_grid(grid):
    """Prints the Sudoku grid in a readable format."""
    for i in range(9):
        for j in range(9):
            print(grid[i][j], end=" ")
        print()


def find_empty(grid):
    """Finds an empty cell in the grid (represented by 0)."""
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j  
    return None


def is_valid(grid, num, pos):
    """Checks whether placing 'num' at position 'pos' is valid."""
    row, col = pos

    
    if num in grid[row]:
        return False

    
    for i in range(9):
        if grid[i][col] == num:
            return False

    
    box_x = col // 3
    box_y = row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if grid[i][j] == num:
                return False

    return True


def solve_sudoku(grid):
    """Solves the Sudoku puzzle using backtracking."""
    find = find_empty(grid)
    if not find:
        return True  
    else:
        row, col = find

    for num in range(1, 10):
        if is_valid(grid, num, (row, col)):
            grid[row][col] = num

            if solve_sudoku(grid):
                return True

            
            grid[row][col] = 0

    return False



sudoku_grid = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print("Unsolved Sudoku:")
print_grid(sudoku_grid)

if solve_sudoku(sudoku_grid):
    print("\nSolved Sudoku:")
    print_grid(sudoku_grid)
else:
    print("No solution exists.")
