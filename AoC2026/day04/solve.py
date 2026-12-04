# Day 4: Perilous Pier
# https://adventofcode.com/2026/day/4


INPUT = "inputs/day4.txt"


class Solution:
    def perilous_pier(self) -> int:
        tot_instr = 0

        def compare(stamp: str, line: str) -> tuple[bool, str]:
            l_s = len(stamp)
            for i in range(0, len(line), l_s):
                sub_line = line[i : i + len(stamp)]

                for j in range(l_s):
                    if stamp[j] != sub_line[j] and sub_line[j] != "?":
                        if stamp[j] != "?":
                            return False, stamp
                        else:
                            stamp = stamp[:j] + sub_line[j] + stamp[j + 1 :]
            return True, stamp

        # This is the solution for part 2: to get part one you have to go
        # through each line and produce a valid set_instr for it
        with open(INPUT) as f:
            line = ""
            for l in f:
                line += l.strip()

                valid = False
                set_instr = ""

            while not valid:
                set_instr += line[len(set_instr)]
                new_line = (
                    line
                    if (len(line) % len(set_instr)) == 0
                    else (line + "?" * (len(set_instr) - (len(line) % len(set_instr))))
                )

                valid, seal = compare(set_instr, new_line)
                print("valid, seal: ", valid, seal)

            tot_instr += len(set_instr)

        return tot_instr


solver = Solution()
result = solver.perilous_pier()
print(result)
