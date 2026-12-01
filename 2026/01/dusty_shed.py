import math

with open("../01/input.txt", "r", encoding="utf-8") as file:
    ids = [int(id) for id in file]
    counts = {}
    for id in ids:
        if id not in counts:
            counts[id] = 0
        counts[id] = counts[id] + 1

    id_unique = list(set(ids))
    id_unique.sort(key=lambda x: counts[x])

    print(math.prod(id_unique[-3:]))
    print(math.prod(id_unique[:3]))
