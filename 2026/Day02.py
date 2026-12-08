from contextlib import ExitStack
from enum import IntEnum
import io


def gen_path():
    while True:
        yield "r"
        yield "o"
        yield "y"
        yield "g"
        yield "b"
        yield "v"


class Color(IntEnum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

    def get_distance(self, next):
        res = next - self
        if res <= 0:
            res = 6 + res
        return res


class Robot:
    def __init__(self, program: str):
        self.program = program.strip()

    def get_length_naive(self) -> int:
        path = gen_path()
        next(path)
        length = 0
        for i in self.program:
            for x in path:
                length += 1
                if x == i:
                    # print(f"{i} : {length}")
                    break
        return length

    def get_length(self) -> int:
        prev: Color = Color.r
        length = 0
        for i in self.program:
            cur = Color[i]
            dist = prev.get_distance(cur)
            length += dist
            prev = cur
        return length

    def get_max_length(self) -> int:
        counts = {}
        for i in "rvbgyo":
            counts[i] = 0
        for i in self.program:
            counts[i] += 1

        program = ""
        length = 6 * counts["r"]
        program += counts["r"] * "r"
        prev = Color.r
        for i in "vbgyo":
            program += counts[i] * i
            if counts[i] >= 1:
                add = prev.get_distance(Color[i])
                length += add
                prev = Color[i]
            if counts[i] >= 2:
                add = 6 * (counts[i] - 1)
                length += 6 * (counts[i] - 1)

        return length


if __name__ == "__main__":
    sample0 = Robot("obbvb")
    sample1 = Robot("roygbv")
    sample2 = Robot("vbgyor")
    sample3 = Robot("vvvvvv")

    print(f"sample0: {sample0.get_length()}")
    print(f"sample1: {sample1.get_length()}")
    print(f"sample2: {sample2.get_length()}")
    print(f"sample3: {sample3.get_length()}")

    robot = Robot(io.open("data/Day02.txt").read())

    print(robot.get_length())

    sample4 = Robot("rybryb")
    sample5 = Robot("vrvbvg")
    sample6 = Robot("groovyyoyo")
    sample7 = Robot("roygbvroygbvroygbv")
    print(sample4.get_max_length())
    print(sample5.get_max_length())
    print(sample6.get_max_length())
    print(sample7.get_max_length())

    print(robot.get_max_length())
