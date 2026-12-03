# Day 3: Foggy Forest
# https://adventofcode.com/2026/day/3
class Solution:
    def foggy_forest(self, filename):
        tot_squares = 0
        forest = []

        with open(filename) as f:
            # Read forest
            for line in f:
                curr_line = line.strip()
                tiles = []
                for tile_nr in range(len(curr_line)):
                    tiles.append(curr_line[tile_nr])
                forest.append(tiles)

        ROWS = len(forest)
        COLS = len(forest[0])

        def search_squares(r: int, c: int) -> int:
            i, j = 1, 1
            squares_found = 0
            while r + i < ROWS and c + j < COLS:
                # If remaining 3 vertexes == "#" a square is found
                if forest[r + i][c] == forest[r][c + j] == forest[r + i][c + j] == "#":
                    squares_found += 1
                i += 1
                j += 1

            return squares_found

        def search_oblique_sqs(r: int, c: int) -> int:
            squares_found = 0
            for i in range(1, ROWS):
                for j in range(1, COLS):
                    if (
                        (r + i < ROWS)
                        and (c - j >= 0)
                        and (r + j < ROWS)
                        and (c + i < COLS)
                        and (r + i + j < ROWS)
                        and (0 <= c + i - j < COLS)
                    ) and (
                        forest[r + i][c - j]
                        == forest[r + j][c + i]
                        == forest[r + i + j][c + i - j]
                        == "#"
                    ):
                        squares_found += 1
                    j += 1
                i += 1

            return squares_found

        for row in range(ROWS):
            for col in range(COLS):
                # Found potential first square vertex
                if forest[row][col] == "#":
                    tot_squares += search_squares(row, col) + search_oblique_sqs(
                        row, col
                    )  # Solution part 2 requires looking for oblique squares too

        return tot_squares


filename = "inputs/day3.txt"
solver = Solution()
solver.foggy_forest(filename)

print(solver.foggy_forest(filename))
