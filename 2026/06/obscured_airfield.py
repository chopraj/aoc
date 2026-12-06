with open("../06/input.txt", "r", encoding="utf-8") as file:
    conns = [line[:-1] for line in file]
    counts = {}

    for conn in conns:
        conn = conn.split("-")
        for nei in conn[1].split(","):
            if nei not in counts:
                counts[nei] = 0
            counts[nei] += 1
            if conn[0] not in counts:
                counts[conn[0]] = 0
            counts[conn[0]] += 1

    valid = set()
    for k, v in counts.items():
        if v != 4:
            continue
        valid.add(k)

    while len(valid) != 1:
        counts = {}
        for conn in conns:
            conn = conn.split("-")
            if conn[0] not in valid:
                continue
            for nei in conn[1].split(","):
                if nei not in valid:
                    continue
                if nei not in counts:
                    counts[nei] = 0
                counts[nei] += 1
                if conn[0] not in counts:
                    counts[conn[0]] = 0
                counts[conn[0]] += 1

        valid = set()
        for k, v in counts.items():
            if v != 4:
                continue
            valid.add(k)
    print(valid)
