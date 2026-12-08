with open("../08/input.txt", "r", encoding="utf-8") as file:
    instructions = [line[:-1] for line in file]
    seed = instructions[0].split(":")[1][1:]
    start = int(instructions[1].split(":")[1][1:])
    length = int(instructions[2].split(":")[1][1:])

    pw = seed
    step = 1
    while len(pw) <= start + length:
        new_part = pw[step - 1 : step - 1 + step][::-1]
        pw += new_part
        step += 1
    print(pw[start - 1 : start + length - 1])
