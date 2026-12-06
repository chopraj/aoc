seen = set()
# "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"

curr = []
curr.append(0)
while curr:
    c = curr.pop()
    if c in seen:
        continue
    if len(str(c)) > 4:
        continue
    seen.add(c)

    s = str(c)
    new_s = ""
    for char in s:
        if char == "1":
            new_s += "9"
        else:
            new_s += char
    curr.append(int(new_s))

    curr.append(int(s + "5"))
    curr.append(int(c // 3))

    s = str(c)
    new_s = ""
    for char in s:
        if char == "0":
            new_s += "1"
        else:
            new_s += char
    curr.append(int(new_s))

    curr.append(int(str(oct(c)[2:])))

    curr.append(int(s + "9"))

    curr.append(c * 7)
    if len(s) == 1:
        curr.append(0)
    else:
        curr.append(int(s[:-1]))

    curr.append(c * 9)
print(sum(seen))
