# Day 6: Obscured Airfield
# https://adventofcode.com/2026/day/6

from collections import deque

INPUT = "inputs/day6.txt"


class Solution:
    def __init__(self) -> None:
        # Populate dict with lights and their adjacencies
        self.grid_dict: dict[str, list[str]] = {}
        with open(INPUT) as file:
            for line in file:
                line = line.strip()
                light, connected_lights = line.split("-")
                lights_ids = connected_lights.split(",")

                if light not in self.grid_dict:
                    self.grid_dict[light] = lights_ids
                else:
                    for id in lights_ids:
                        self.grid_dict[light].append(id)

                for id in lights_ids:
                    if id in self.grid_dict:
                        self.grid_dict[id].append(light)
                    else:
                        self.grid_dict[id] = [light]

        # print(self.grid_dict)

    def obscured_airfield(self):
        res = []

        def shortest_dist_from_border(start: str) -> int | None:
            queue = deque([(start, 0)])
            visited: set[str] = {start}

            while queue:
                curr, dist = queue.popleft()
                neighbors: list[str] = self.grid_dict[curr]
                print("neighbors ", neighbors, " of ", curr)

                if curr != start and len(neighbors) < 4:
                    return dist

                for nxt in neighbors:
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, dist + 1))

            return None

        for light, adj_lights in self.grid_dict.items():
            if len(adj_lights) == 4:
                distance_from_borders: list[int] = []
                for adj_light in adj_lights:
                    min_d = shortest_dist_from_border(adj_light)
                    distance_from_borders.append(min_d)

                # Case all distances are equal, return light
                center = True
                if len(distance_from_borders) > 0:
                    for d in distance_from_borders:
                        if d != distance_from_borders[0] or d == 1000000:
                            center = False
                    if center:
                        res.append([light, distance_from_borders])
        return res


solver = Solution()
result = solver.obscured_airfield()

print("The light in the middle is: ", result)
