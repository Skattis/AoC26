from collections import Counter
import math


def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return [int(line) for line in f.read().split("\n")]


def solve(puzzle):
    amount_to_id = dict()
    for item_id in puzzle:
        amount_to_id[item_id] = amount_to_id.get(item_id, 0) + 1

    amount_id = sorted([(amount, id) for id, amount in amount_to_id.items()])
    res_one = amount_id[-1][1] * amount_id[-2][1] * amount_id[-3][1]
    res_two = amount_id[0][1] * amount_id[1][1] * amount_id[2][1]
    return res_one, res_two


def solve_alt(puzzle):
    c = Counter(puzzle)
    res_one = math.prod([line[0] for line in c.most_common(3)])
    res_two = math.prod([line[0] for line in c.most_common()[-3:]])
    return res_one, res_two


if __name__ == "__main__":
    fname = "01.txt"
    # fname = "example.txt"
    puzzle = read_puzzle(fname)
    sol = solve(puzzle)
    print(sol)
    sol = solve_alt(puzzle)
    print(sol)
