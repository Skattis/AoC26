def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return f.read()


def reset_pos(pos):
    base = 6
    if pos < 6:
        return pos
    for i in range(6):
        if pos % (base + i) == 0:
            return i
    print("SHouldnt happen", pos)
    assert False


# would be cooler with graph or w/o repetition of chars
def solve_pt_one(puzzle):
    path = "roygbvroygbv"
    pos = 0
    distance_traveled = 0

    for instruction in puzzle:
        for _ in range(6):
            pos += 1
            distance_traveled += 1
            current = path[pos]
            if instruction == current:
                break
        pos = reset_pos(pos)
    return distance_traveled


def solve_pt_two(puzzle):
    char_to_count = dict()
    for chr in puzzle:
        char_to_count[chr] = char_to_count.get(chr, 0) + 1
    rearranged_programm = ""

    rearr_order = "rvbgyo"
    for instruction in rearr_order:
        amount = char_to_count.get(instruction)
        if amount is None:
            continue
        rearranged_programm += instruction * amount

    return solve_pt_one(rearranged_programm)


if __name__ == "__main__":
    fname = "02.txt"
    # fname = "example.txt"
    puzzle = read_puzzle(fname)
    sol_one = solve_pt_one(puzzle)
    print(sol_one)
    sol_two = solve_pt_two(puzzle)
    print(sol_one, sol_two)
