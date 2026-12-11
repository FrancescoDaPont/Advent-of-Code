INPUT = "inputs/day7.txt"


class Solution:
    def lava_flows(self):
        coord_dict = {}

        with open(INPUT) as f:
            for line in f:
                line = line.strip().split(" ")

                dict_key = line[0]
                dict_entry = line[1:]
                coord_dict[dict_key] = dict_entry

            print(coord_dict)

        def find_coord(in_key: str) -> str:

            if in_key in coord_dict:
                seq_coord = coord_dict[in_key]

                # Case "A is at 10606,13707"
                if len(seq_coord) == 3:
                    return seq_coord[2]

                # Case "B is +17,-161 from A"
                elif len(seq_coord) == 4:
                    coord_from = find_coord(seq_coord[3])
                    coords = coord_from.split(",")

                    deltas = seq_coord[1].split(",")

                    x = float(coords[0]) + float(deltas[0])
                    y = float(coords[1]) + float(deltas[1])

                    return str(x) + "," + str(y)

                # Case "SHOVEL is between F and C"
                else:
                    coords_a = find_coord(seq_coord[2])
                    coords_b = find_coord(seq_coord[4])

                    coords_a = coords_a.split(",")
                    coords_b = coords_b.split(",")

                    new_x = (float(coords_a[0]) + float(coords_b[0])) / 2
                    new_y = (float(coords_a[1]) + float(coords_b[1])) / 2

                    return str(new_x) + "," + str(new_y)
            else:
                for k, seq in coord_dict.items():
                    print(k, seq)
                    # Case "KBH is +9,+9 from X" with X not present as a key
                    if len(seq) == 4 and seq[3] == in_key:
                        print(seq)
                        key_coords = find_coord(k)

                        key_coords = key_coords.split(",")
                        key_x = key_coords[0]
                        key_y = key_coords[1]

                        deltas = seq[1].split(",")
                        delta_x = deltas[0]
                        delta_y = deltas[1]

                        input_coord_x = float(key_x) - float(delta_x)
                        input_coord_y = float(key_y) - float(delta_y)

                        return str(input_coord_x) + "," + str(input_coord_y)

                    # Case "KBH is between NB and CTNSRS"
                    elif len(seq) == 5 and (seq[2] == in_key or seq[4] == in_key):
                        other_key = ""
                        find_first = True

                        if seq[2] == in_key:
                            other_key = seq[4]
                        else:
                            other_key = seq[2]
                            find_first = False

                        key_coords = find_coord(k)
                        other_key_coords = find_coord(other_key)

                        key_coords = key_coords.split(",")
                        key_x = key_coords[0]
                        key_y = key_coords[1]

                        other_key_coords = other_key_coords.split(",")
                        other_key_x = other_key_coords[0]
                        other_key_y = other_key_coords[1]

                        if find_first:
                            delta_x = float(other_key_x) - float(key_x)
                            delta_y = float(other_key_y) - float(key_y)
                        else:
                            delta_x = float(other_key_x) - float(key_x)
                            delta_y = float(other_key_y) - float(key_y)

                        ret_x = float(key_x) - delta_x
                        ret_y = float(key_y) - delta_y

                        return str(ret_x) + "," + str(ret_y)

            return "ERROR"

        return find_coord("X")


solver = Solution()
result = solver.lava_flows()
print(result)
