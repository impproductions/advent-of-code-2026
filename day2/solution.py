from pathlib import Path

current_dir = Path(__file__).parent
input_file = Path(current_dir, "input.txt")

lines = input_file.read_text().splitlines()
prog = "vrvbvg"
prog = lines[0]
rep = "roygbv"
rev = {v: k for k, v in enumerate(rep)}


def dist(a, b):
    if a == b:
        return len(rep)
    return (rev[a] - rev[b]) % len(rep)


def part1():
    tot = dist(prog[0], "r")
    for i in range(1, len(prog)):
        tot += dist(prog[i], prog[i - 1])
    return tot


def part2():
    cnt = {}
    for c in prog:
        cnt[c] = cnt.get(c, 0) + 1
    ordered = ""
    for c in "rvbgyo":
        ordered += c * cnt.get(c, 0)
    tot = sum(dist(ordered[i], ordered[i - 1]) for i in range(1, len(ordered)))
    return tot + len(rep)  # first red


print(part1())
print(part2())
