import heapq
import math
import io

sample = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def load(data: io.TextIOBase) -> list[int]:
    lines = data.read().split("\n")
    res = [int(x.strip()) for x in lines if x.strip() != ""]
    return res


def solve1(data: list[int]) -> int:
    counts = {}
    for i in data:
        if i not in counts:
            counts[i] = 0
        counts[i] += 1

    tops = heapq.nlargest(3, counts.items(), lambda v: v[1])
    result = math.prod([x[0] for x in tops])
    return result


def solve2(data: list[int]) -> int:
    counts = {}
    for i in data:
        if i not in counts:
            counts[i] = 0
        counts[i] += 1

    tops = heapq.nsmallest(3, counts.items(), lambda v: v[1])
    result = math.prod([x[0] for x in tops])
    return result


if __name__ == "__main__":
    # data = load(io.StringIO(sample))
    data = load(io.open("data/Day01.txt"))
    print(solve2(data))
