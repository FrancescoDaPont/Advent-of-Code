# Day 5: Rhythmic Factory
# https://adventofcode.com/2026/day/5
import re
from collections import deque

INPUT = "inputs/day5.txt"


class Solution:
    def rhythmic_factory(self) -> int:
        result: set = set()
        input_file = ""

        with open(INPUT) as f:
            for line in f:
                input_file += line
        # print(input_file)

        buttons = re.findall(r"\[([\w/*->]+)\]", input_file)
        print("buttons: ", buttons)

        def solve_button(display: str, button: str):
            if len(button) < 1:
                return "ERROR: button must be at least 1 char long"

            if button[0] == "*":
                display = str(int(display) * int(button[1]))
            elif button[0] == "/":
                display = str(int(display) // int(button[1]))
            elif button == "oct":
                display = oct(int(display))[2:]
            elif button == "bksp":
                display = display[:-1] if len(display) > 1 else "0"
            elif len(button) == 4 and button[1:3] == "->":
                display = display.replace(button[0], button[3])
            else:
                display = (display + button) if display != "0" else button

            return display

        # print(solve_button("65", "5"))

        # Generate all unique sequences of 3 buttons:
        sequences: list[list[str]] = []
        for i in range(len(buttons)):
            for j in range(len(buttons)):
                for k in range(len(buttons)):
                    sequences.append([buttons[i], buttons[j], buttons[k]])

        for seq in sequences:
            display = "0"
            # Execute all three button actions
            for button_pressed in seq:
                display = solve_button(display, button_pressed)

            result.add(int(display))

        return sum(list(result))

    # Second part solution, it uses BFS!
    def rhythmic_factory_p2(self) -> int:
        input_file = ""
        visited = set()

        with open(INPUT) as f:
            for line in f:
                input_file += line

        buttons = re.findall(r"\[([\w/*->]+)\]", input_file)
        print("buttons: ", buttons)

        def solve_button(display: str, button: str):
            if len(button) < 1:
                return "ERROR: button must be at least 1 char long"

            if button[0] == "*":
                display = str(int(display) * int(button[1]))
            elif button[0] == "/":
                display = str(int(display) // int(button[1]))
            elif button == "oct":
                display = oct(int(display))[2:]
            elif button == "bksp":
                display = display[:-1] if len(display) > 1 else "0"
            elif len(button) == 4 and button[1:3] == "->":
                display = display.replace(button[0], button[3])
            else:
                display = (display + button) if display != "0" else button

            return display

        queue = deque(["0"])

        # Generate ALL unique display_numbers < 10000:
        while queue:
            display = queue.popleft()
            val = int(display)

            if val in visited or val > 9999:
                continue

            for b in buttons:
                new_display = solve_button(display, b)
                new_val = int(new_display)
                if new_val <= 9999 and new_val not in visited:
                    queue.append(new_display)

            visited.add(val)

        return sum(list(visited))


solver = Solution()
result = solver.rhythmic_factory()
result_p2 = solver.rhythmic_factory_p2()

print(result)
print(result_p2)
