from pathlib import Path
from math import prod
from operator import itemgetter

current_dir = Path(__file__).parent
input_file = Path(current_dir, "input.txt")

lines = input_file.read_text().splitlines()
nums = list(map(int, lines))


def part1():
    cnt = {}

    for n in nums:
        cnt[n] = cnt.get(n, 0) + 1

    return prod(k for k, v in sorted(cnt.items(), key=itemgetter(1))[-3:])


def part2():
    cnt = {}

    for n in nums:
        cnt[n] = cnt.get(n, 0) + 1

    return prod(k for k, v in sorted(cnt.items(), key=itemgetter(1))[:3])


print(part1())
print(part2())
