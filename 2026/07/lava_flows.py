with open("../07/input.txt", "r", encoding="utf-8") as file:
    instructions = [line[:-1] for line in file]
    placement = {}
    seen = set()

    def findLoco(target, i):
        if target in placement:
            return placement[target]
        if i in seen:
            return None
        seen.add(i)
        print(target)

        for i, ins in enumerate(instructions):
            p = ins.split(" ")
            if p[0] == target:
                if "at" in ins:
                    ins = ins.split(" ")
                    pos = ins[-1].split(",")
                    ans = (int(pos[0]), int(pos[1]))
                    placement[target] = ans
                    return ans
                elif "from" in ins:
                    parsed = ins.split(" ")
                    diff = parsed[2].split(",")
                    reference = parsed[-1]
                    ref_pos = findLoco(reference, i)
                    if not ref_pos:
                        continue
                    ans = (ref_pos[0] + int(diff[0]), ref_pos[1] + int(diff[1]))
                    placement[target] = ans
                    return ans
                elif "between" in ins:
                    parsed = ins.split(" ")
                    one = findLoco(parsed[-1], i)
                    two = findLoco(parsed[-3], i)
                    if not one or not two:
                        continue
                    ans = ((one[0] + two[0]) / 2, (one[1] + two[1]) / 2)
                    placement[target] = ans
                    return ans
            elif "from" in ins and p[-1] == target:
                parsed = ins.split(" ")
                diff = parsed[2].split(",")
                reference = parsed[0]
                ref_pos = findLoco(reference, i)
                if not ref_pos:
                    continue
                ans = (ref_pos[0] - int(diff[0]), ref_pos[1] - int(diff[1]))
                placement[target] = ans
                return ans
        return None

    for i, ins in enumerate(instructions):
        target = ins.split(" ")[0]
        findLoco(target, i)
        seen.clear()

    print(findLoco("NP", None))
