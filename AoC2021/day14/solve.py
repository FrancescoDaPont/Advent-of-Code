# Day 14: Extended Polymerization
# AB -> C, if A adjacent B, insert C in the middle
# Insertions simultaneously
# NCNBCHB

# Apply 10 steps
# Find most common elements and least common elements,
# take qty of most common - qty of least common elem

"""
ZZ: 1
ZZ -> 2ZZ
2ZZ -> 2(ZZ) -> 4ZZ

NN, NC, CB -> HB, NC, CN, NB, BC, CH
HB, NC, CN, NB, BC, CH -> HC, CB, 2NB, BC
"""

from collections import Counter

INPUT = r"inputs21\day14.txt"


class Solution:
    def extended_polymerization(self, steps: int):
        template = ""
        insertion_dict = {}

        with open(INPUT) as f:
            counter = 0
            for line in f:
                line.strip()
                if counter == 0:
                    template = line
                if counter > 1:
                    pair_insertion = line.strip().split(" -> ")
                    insertion_dict[pair_insertion[0]] = pair_insertion[1]

                counter += 1

        for step in range(steps):
            polymer = template[0]
            for i in range(len(template) - 1):
                subs = template[i : i + 2]
                # print("subs: ", subs)
                if subs in insertion_dict:
                    letter_to_insert: str = insertion_dict[subs]
                    polymer += letter_to_insert + subs[1]
            template: str = polymer

            print("\nat step: ", step)

        c = Counter(template)
        print(c)

        for elem, qty in c.items():
            print(elem, qty)

        mc = c.most_common(1)
        lc = c.most_common(len(c))
        lc = lc[-1]

        return mc[0][1] - lc[1]

    def extended_poly_2(self, steps: int):
        template = ""
        insertion_dict = {}

        with open(INPUT) as f:
            counter = 0
            for line in f:
                line.strip()
                if counter == 0:
                    template = line
                if counter > 1:
                    pair_insertion = line.strip().split(" -> ")
                    insertion_dict[pair_insertion[0]] = [
                        pair_insertion[0][0] + pair_insertion[1],
                        pair_insertion[1] + pair_insertion[0][1],
                    ]

                counter += 1
            print(insertion_dict)

            new_template: dict[str, int] = {}
            template = template.strip()

            for i in range(len(template) - 1):
                subs = template[i : i + 2]
                if subs not in new_template:
                    new_template[subs] = 1
                else:
                    new_template[subs] += 1
            print("new templ: ", new_template)

            iteration_dict = Counter(template)
            print("IT: ", iteration_dict)

            for _ in range(steps):
                next_template_dict: dict[str, int] = {}

                for sub, qty in new_template.items():
                    arr_subs: list[str] = insertion_dict[sub]
                    iteration_dict[arr_subs[0][1]] += qty
                    for s in arr_subs:
                        if s not in next_template_dict:
                            next_template_dict[s] = qty
                        else:
                            next_template_dict[s] += qty

                new_template = next_template_dict
                print("Next template: ", next_template_dict)

            print(iteration_dict)
            most_common = iteration_dict.most_common(1)[0][1]
            least_common = iteration_dict.most_common(None)[-1][1]
            return most_common - least_common


solver = Solution()
result = solver.extended_poly_2(40)

print("RESULT: \n", result)
