input = "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"

curr = []
curr.append(0)
iterations = 0
while iterations < 3:
    for _ in range(len(curr)):
        c = curr.pop(0)
        s = str(c)

        # change all 1 to 9
        new_s = ""
        for char in s:
            if char == "1":
                new_s += "9"
            else:
                new_s += char

        curr.append(int(new_s))

        # append 5
        if len(s) < 4:
            curr.append(int(s + "5"))
        else:
            curr.append()

        # divide by 3 rounded down
        curr.append(int(c // 3))

        # change all 0 to 1s
        new_s = ""
        for char in s:
            if char == "0":
                new_s += "1"
            else:
                new_s += char

        curr.append(int(new_s))

        # octal
        curr.append(int(str(oct(c)[2:])))

        curr.append(int(s + "9"))

        curr.append(c * 7)

        # backspace
        if len(s) == 1:
            curr.append(0)
        else:
            curr.append(int(s[:-1]))

        curr.append(c * 9)
    iterations += 1

print(sum(set(curr)))
