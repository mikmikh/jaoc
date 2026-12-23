

def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda l: list(l.strip()), rf.readlines()))
    rows, cols = len(data), len(data[0])
    res = 0
    for r in range(rows-1):
        for c in range(cols-1):
            size = min(rows-r, cols-c)
            for s in range(1,size):
                corners = [
                    data[r][c],
                    data[r+s][c],
                    data[r][c+s],
                    data[r+s][c+s],
                ]
                if all(v == '#' for v in corners):
                    print(r,c,s)
                    res += 1
    print(res)


if __name__ == '__main__':
    main()
