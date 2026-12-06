def get_robot_distance(file_name):
    ct = 0
    MOD = 6
    order = {
        "r": 0,
        "v": 1,
        "b": 2,
        "g": 3,
        "y": 4,
        "o": 5
    }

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

        max_dist_s = sorted(s, key=lambda x: (order.get(x, 99)))

        prev = "r"
        for c in max_dist_s:
            if c == prev:
                ct += 6
            else:
                ct += (mapping[c] - mapping[prev]) % MOD 
                prev = c

    return ct

print(get_robot_distance("input.txt"))
