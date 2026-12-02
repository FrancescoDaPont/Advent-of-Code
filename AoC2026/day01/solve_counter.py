from collections import Counter
from functools import reduce


# Day 1: Dusty Shed
class Solution:
    def dusty_shed(self, filename) -> int:
        IDs = []

        with open(filename) as f:
            for line in f:
                number = int(line.strip())

                IDs.append(number)

            # mc = Counter(IDs).most_common(3)
            mc = Counter(IDs).most_common(len(IDs))

            return reduce(lambda result, curr_tuple: result * curr_tuple[0], mc[-3:], 1)


filename = "inputs/day1_1.txt"
solver = Solution()
solver.dusty_shed(filename)

print(solver.dusty_shed(filename))
