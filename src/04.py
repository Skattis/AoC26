import itertools


def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return [line for line in f.read().split("\n")]


def find_min_instructions(barcode):
    colors = set(barcode)
    lenght = len(barcode)

    pattern = ""
    for char in barcode:
        pattern += char
        contains = True
        for col in colors:
            if col not in pattern:
                contains = False
                break
        if contains:
            len_pattern = len(pattern)
            word = pattern * (lenght // len_pattern)
            remainder = lenght % len_pattern
            if remainder != 0:
                for i in range(remainder):
                    word += pattern[i]
            if word == barcode:
                return len(pattern)

    return 0
    assert False


def solve_pt_one(puzzle):
    total_instructions = 0
    colors = "roygbv"

    for barcode in puzzle:
        if "?" in barcode:
            # hier den letzen buchstaben finden
            # alle buchstaben rausschreiben
            # alle vorhandenen buchstaben durchprobieren
            # (aber nur bis zum letzen vorhandenen)
            # barcode kleiner machen, ab letzen buchstaben abschneiden
            i = len(barcode) - 1
            closing_question_marks = 0
            while i >= 0:
                char = barcode[i]
                if char in colors:
                    break
                i -= 1
                closing_question_marks += 1
            remaining_barcode = barcode[: i + 1]
            if not remaining_barcode:
                total_instructions += 1
                continue
            existing_colors = list(set(remaining_barcode) - {"?"})
            q_pos = [i for i, char in enumerate(remaining_barcode) if char == "?"]

            # alle permutationen mit zurücklegen
            combs = itertools.product("".join(existing_colors), repeat=len(q_pos))
            minins = None
            for comb in combs:
                tmp_code = ""
                j = 0
                for char in remaining_barcode:
                    if char == "?":
                        tmp_code += comb[j]
                        j += 1
                    else:
                        tmp_code += char
                ins = find_min_instructions(tmp_code)
                if minins is None or minins > ins:
                    minins = ins

            total_instructions += minins
        else:
            total_instructions += find_min_instructions(barcode)

    return total_instructions


def pattern_matches(pattern, barcode):
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        if pattern[i % len(pattern)] == "?":
            pattern = (
                pattern[: i % len(pattern)]
                + barcode[i]
                + pattern[i % len(pattern) + 1 :]
            )
        if barcode[i] != pattern[i % len(pattern)]:
            return False
    return True


def solve_pt_two(puzzle):
    barcode = "".join(puzzle)
    pattern = ""
    for i in range(len(barcode)):
        pattern += barcode[i]
        if pattern_matches(pattern, barcode):
            return len(pattern)
    return 0


if __name__ == "__main__":
    fname = "04.txt"
    puzzle = read_puzzle(fname)
    sol_one = solve_pt_one(puzzle)
    sol_two = solve_pt_two(puzzle)
    print(sol_one, sol_two)
