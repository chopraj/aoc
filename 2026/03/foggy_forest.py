TREE = "#"
G = "."


def count_squares_pr1(forest, r, c):
    ans = 0
    if forest[r][c] == G:
        return ans

    top_right_corners = []
    for cp in range(c + 1, len(forest[r])):
        if forest[r][cp] == TREE:
            top_right_corners.append((r, cp))

    bot_left_corners = []
    for rp in range(r + 1, len(forest)):
        if forest[rp][c] == TREE:
            bot_left_corners.append((rp, c))

    for trr, trc in top_right_corners:
        for blr, blc in bot_left_corners:
            if forest[blr][trc] == TREE and trc - c == blr - r:
                ans += 1

    return ans


def dist(p1, p2):
    return (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2


def is_square(p1, p2, p3, p4):
    print(p1, p2, p3, p4)

    one = dist(p1, p2) == dist(p1, p3)
    two = dist(p4, p2) == dist(p4, p3)
    three = dist(p1, p2) == dist(p4, p3)
    four = dist(p1, p4) == dist(p2, p3)
    return one and two and three and four


with open("../03/input.txt", "r", encoding="utf-8") as file:
    forest = [[g for g in line][:-1] for line in file]
    ans = 0
    trees = []
    for r in range(len(forest)):
        for c in range(len(forest[0])):
            if forest[r][c] == TREE:
                trees.append((r, c))
    print(trees, len(trees))
    for t1 in range(len(trees)):
        for t2 in range(t1 + 1, len(trees)):
            for t3 in range(t2 + 1, len(trees)):
                p1, p2, p3 = trees[t1], trees[t2], trees[t3]
                if dist(p1, p2) != dist(p1, p3):
                    continue
                for t4 in range(t3 + 1, len(trees)):
                    p1, p2, p3, p4 = trees[t1], trees[t2], trees[t3], trees[t4]
                    if is_square(p1, p2, p3, p4):
                        ans += 1

    print(ans)
