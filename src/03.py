def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return [line for line in f.read().split("\n")]

def is_valid(row, col, matrix):
    return row >= 0 and row < len(matrix) and col >= 0 and col < len(matrix[row])

def check_squares(row, col, puzzle):
    possible_cols = []

    for cl in range(col, len(puzzle)):
        if cl == col:
            continue
        char = puzzle[row][cl]
        if char == "#":
            possible_cols.append(cl)

    num_squares = 0
    x_left = col
    y_top = row
    for p_col in possible_cols:
        x_right = p_col
        distance_x = x_right - x_left
        y_down = y_top + distance_x
        if is_valid(y_down, col, puzzle) and puzzle[y_down][x_left] == "#" and puzzle[y_down][x_right] == "#":
            num_squares += 1

    return num_squares

def solve_pt_one(puzzle):
    amount = 0
    for row, line in enumerate(puzzle):
        for col, chr in enumerate(line):
            if chr == "#" and is_valid(row + 1, col, puzzle) and is_valid(row, col + 1, puzzle):
                amount += check_squares(row, col, puzzle)
    return amount

def check_rot_squares(row, col, puzzle):
    # Idea: get possible right corner for this position
    # also get dst and y_dst to compute rotated squares
    rows = len(puzzle)
    cols = len(puzzle[0])
    poss_corner = []
    for r in range(row, rows):
        for c in range(col + 1, cols):
            if puzzle[r][c] == "#":
                if row == r:
                    dst = abs(col - c)
                    y_dst = 0
                else:
                    dst = abs(row - r) + abs(col - c)
                    y_dst = abs(row - r)
                poss_corner.append((r, c, dst, y_dst))

    num_squares = 0
    for r, c, dst, y_dst in poss_corner:
        # squares which are not rotated
        if row == r:
            y_down = row + dst
            if is_valid(y_down, col, puzzle) and puzzle[y_down][col] == "#" and puzzle[y_down][c] == "#":
                num_squares += 1

        # rotated squares
        else:
            # compute positions, e.g.:
            # left corner row=0 col=1 right (possible) corner r = 1 c = 4
            # (y_l, x_l) = (0,1), (y_r, x_r) = (1, 4)
            # dst = 1 + 3 and y_dst = 1
            # -> This would lead to the possible lower corners:
            # left: (y_l + (dst - y_dst), x_l - y_dst)
            # right (y_r + (dst - y_dst), x_r - y_dst)
            y_down_left = row + (dst - y_dst)
            y_down_right = r + (dst - y_dst)
            x_down_left = col - y_dst
            x_down_right = c - y_dst
        
            if not is_valid(y_down_left, x_down_left, puzzle) or not is_valid(y_down_right, x_down_right, puzzle):
                continue
            if puzzle[y_down_left][x_down_left] == "#" and puzzle[y_down_right][x_down_right] == "#":
                num_squares += 1
    return num_squares

def solve_pt_two(puzzle):
    amount = 0
    for row, line in enumerate(puzzle):
        for col, chr in enumerate(line):
            if chr == "#" and is_valid(row + 1, col, puzzle) and is_valid(row, col + 1, puzzle):
                amount += check_rot_squares(row, col, puzzle)
    return amount





if __name__ == "__main__":
    fname = "03.txt"
    # fname = "example.txt"
    puzzle = read_puzzle(fname)
    sol_one = solve_pt_one(puzzle)
    sol_two = solve_pt_two(puzzle)
    print(sol_one, sol_two)
