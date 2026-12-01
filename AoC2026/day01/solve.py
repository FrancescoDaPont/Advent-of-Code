# Day 1: Dusty Shed
class Solution:
    def dusty_shed(self, filename) -> int:
        ID_dict: dict[int, int] = {}

        with open(filename) as f:
            for line in f:
                number = int(line.strip())

                if number in ID_dict:
                    ID_dict[number] += 1
                else:
                    ID_dict[number] = 1

            l = sorted(ID_dict.items(), key=lambda t: t[-1], reverse=True)

            return l[-1][0] * l[-2][0] * l[-3][0]


filename = "inputs/day1_1.txt"
solver = Solution()
solver.dusty_shed(filename)

print(solver.dusty_shed(filename))
