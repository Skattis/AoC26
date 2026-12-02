def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return


def solve_pt_one(puzzle):
    return puzzle


def solve_pt_two(puzzle):
    return puzzle


def is_valid(row, col, matrix):
    valid_vertical = row >= 0 and row < len(matrix)
    valid_horizontal = col >= 0 and col < len(matrix[row])
    return valid_vertical and valid_horizontal


if __name__ == "__main__":
    fname = "input.txt"
    fname = "example.txt"
    puzzle = read_puzzle(fname)
    sol_one = solve_pt_one(puzzle)
    print(sol_one)
    sol_two = solve_pt_two(puzzle)
    print(sol_one, sol_two)
