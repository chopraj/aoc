def getInstructions(barcode):
    for attempt in range(1, len(barcode)):
        failed = False

        locks = [None for j in range(attempt)]
        for segment in range(0, len(barcode), attempt):
            for i, lock in enumerate(barcode[segment : segment + attempt]):
                if lock == "?":
                    continue
                if not locks[i]:
                    locks[i] = lock
                if locks[i] != lock:
                    failed = True

        if not failed:
            return attempt
    return len(barcode)


with open("../04/input.txt", "r", encoding="utf-8") as file:
    ans = 0
    barcodes = [line[:-1] for line in file]

    for b in barcodes:
        ans += getInstructions(b)

    print(ans)

    ptinput = ""
    for b in barcodes:
        ptinput += b
    print(getInstructions(ptinput))
