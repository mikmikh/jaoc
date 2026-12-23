import re

#                              1                2                           3      4
REGEX = re.compile(r"(?:(?:acc = acc \+ (-?\d+))|(?:acc = (-?\d+) - acc))(?: if acc ([\<\>]) (-?\d+))?")

def main():
    with open('./input.txt', mode='r') as rf:
        lines = list(map(lambda x: x.strip(), rf.readlines()))
    print(lines)
    acc = 2026
    for line in lines:
        match = REGEX.search(line)
        groups = match.groups()
        print(groups)
        # 0     1   2    3
        # acc+ -acc cond check
        cond = True
        if groups[2] is not None:
            check = int(groups[3])
            cond = (acc < check) if groups[2] == '<' else (acc > check)
        if not cond:
            continue
        if groups[0] is not None:
            acc = acc + int(groups[0])
        else:
            acc = int(groups[1]) - acc
    print(acc)


if __name__ == '__main__':
    main()
