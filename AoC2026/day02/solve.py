# Day 2: Fulminating Farmland
# https://adventofcode.com/2026/day/2
class Solution:
    def fulminating_farmland(self, filename) -> int:
        waypoints = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}
        tot_distance = 0

        with open(filename) as f:
            for line in f:
                robot_program = line.strip()

            # Used to solve part 2
            rearranged_program = []
            for i in range(len(robot_program)):
                rearranged_program.append(robot_program[i])
            rearranged_program.sort(key=lambda ws: waypoints[ws], reverse=True)

        # for command in robot_program: # Sol part 1
        for command in rearranged_program:
            curr_pos = tot_distance % 6
            travelled_distance = abs(waypoints[command] - curr_pos)

            if curr_pos < waypoints[command]:
                tot_distance += travelled_distance
            else:
                tot_distance += 6 - travelled_distance

        return tot_distance


filename = "inputs/day2.txt"
solver = Solution()
solver.fulminating_farmland(filename)

print(solver.fulminating_farmland(filename))
