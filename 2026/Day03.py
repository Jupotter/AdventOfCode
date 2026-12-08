import io

sample1 = """
#...#
.....
.....
.....
#...#
"""
sample2 = """
#..#
.##.
.##.
#..#
"""
sample3 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
    """
sample4 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
sampleMax = """
#####
#####
#####
#####
#####
"""
sampleMax2 = """
#######
#######
#######
#######
#######
#######
#######
"""


class Forest:
    def __init__(self, source: str):
        self.data = set()
        line = 0
        self.length = 0
        count = 0
        for c in source.strip():
            if c == "\n":
                line += 1
                if self.length == 0:
                    self.length = count
                count = 0
                continue
            elif c == "#":
                self.data.add((line, count))
            count += 1

    def __repr__(self) -> str:
        return f"Forest size: {self.length} with {len(self.data)} trees\n{self.data}"
        pass

    def solve1(self):
        count = 0
        for tree in self.data:
            for i in range(1, self.length):
                if self.is_tree_square(tree, i):
                    count += 1
                    print(
                        f"Square found : {tree}, {(tree[0] + i, tree[1])}, {(tree[0], tree[1] + i)}, {(tree[0] + i, tree[1] + i)}"
                    )
        return count

    def is_tree_square(self, tree: tuple[int, int], side: int):
        return (
            (tree[0] + side, tree[1]) in self.data
            and (tree[0], tree[1] + side) in self.data
            and (tree[0] + side, tree[1] + side) in self.data
        )

    def solve2(self):
        count = 0
        for tree in self.data:
            # print(f"Looking for square from tree {tree}")
            for i in range(1, self.length):
                count += self.count_tree_square_rotated(tree, i)
        return count

    def count_tree_square_rotated(self, tree: tuple[int, int], side: int) -> int:
        count = 0
        for x in range(self.length):
            if (
                self.is_tree((tree[0] + side, tree[1] + x))
                and self.is_tree((tree[0] - x, tree[1] + side))
                and self.is_tree((tree[0] + side - x, tree[1] + side + x))
            ):
                # print("Square found")
                count += 1
        return count

    def is_tree(self, pos) -> bool:
        # print(f"Checking {pos} : {pos in self.data}")
        return pos in self.data


def solve(data: str):
    forest = Forest(data)
    print(forest)
    print(f"Solve1: {forest.solve1()}")
    print(f"Solve2: {forest.solve2()}")


if __name__ == "__main__":
    # solve(sample1)
    # solve(sample2)
    # solve(sample3)
    # solve(sample4)
    # solve(sampleMax2)
    solve(io.open("data/Day03.txt").read())
