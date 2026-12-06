import math
from collections import Counter

def get_common_ids(file_name):
    with open(file_name, "r") as f:
        freq = Counter([line.strip() for line in f if line.strip()])
        top_3 = sorted(freq.items(), key=lambda x : -x[1])[:3]
    return math.prod([int(n[0]) for n in top_3])

print(get_common_ids("input.txt"))
