def get_robot_distance(file_name):
    ct = 0
    MOD = 6
    mapping = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    with open(file_name, "r") as f:
        s = f.read().strip()
        prev = "r"
        for c in s:
            if c == prev:
                ct += 6
            else:
                if mapping[c] > mapping[prev]:
                    ct += mapping[c] - mapping[prev]
                else:
                    ct += mapping[c] + (5 - mapping[prev]) + 1
                prev = c

    return ct

print(get_robot_distance("input.txt"))
