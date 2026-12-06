import itertools


def read_puzzle(fname):
    with open(fname, mode="r", encoding="UTF-8") as f:
        return [button[1:-1] for button in f.readline().split()]


def oct(number: str) -> str:
    if number == "0":
        return "0"
    n = int(number)
    octal = ""
    while n > 0:
        octal += str(n % 8)
        n = n // 8
    return octal[::-1]


def bksp(number: str) -> str:
    if number == "0":
        return "0"
    a = number[:-1]
    if not a:
        return "0"
    return a


def div(number: str, divisor: str) -> str:
    return str(int(number) // int(divisor))


def mul(number: str, multiplicator: str) -> str:
    return str(int(number) * int(multiplicator))


def append_digit(number: str, digit: str):
    if number == "0":
        return digit
    return number + digit


def swap(number: str, digit_start: str, digit_end: str):
    num = list(number)
    for i, d in enumerate(number):
        if d == digit_start:
            num[i] = digit_end
    return "".join(num)


def press_button(num: str, button: str):
    if button.isdigit():
        val = append_digit(num, button)
    elif "*" in button:
        val = mul(num, button[1:])
    elif "/" in button:
        val = div(num, button[1:])
    elif button == "oct":
        val = oct(num)
    elif button == "bksp":
        val = bksp(num)
    elif "->" in button:
        d1, d2 = button.split("->")
        val = swap(num, d1, d2)
    else:
        print(button)
        assert False

    return val


def solve_pt_one(puzzle):
    numbers = set()
    iter = itertools.product(puzzle, repeat=3)
    for combination in iter:
        num = "0"
        for button in combination:
            num = press_button(num, button)
        numbers.add(int(num))
    return sum(numbers)


def get_neighbours(num: str, buttons: list):
    nbs = []
    for button in buttons:
        possible_num = press_button(num, button)
        if len(possible_num) <= 4:
            nbs.append(possible_num)
    return nbs


def bfs(buttons):
    visited = {0}
    queue = ["0"]
    while queue:
        num = queue.pop()
        neighbours = get_neighbours(num, buttons)
        for neighbour in neighbours:
            if int(neighbour) not in visited:
                visited.add(int(neighbour))
                queue.append(neighbour)
    return visited


def solve_pt_two(buttons):
    reached_numbers = bfs(buttons)
    return sum(reached_numbers)


if __name__ == "__main__":
    fname = "05.txt"
    puzzle = read_puzzle(fname)
    sol_one = solve_pt_one(puzzle)
    sol_two = solve_pt_two(puzzle)
    print(sol_one, sol_two)
