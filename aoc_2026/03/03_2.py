
def checkSquare(r, c, s, data):
    corners = [
        [r, c],
        [r+s, c],
        [r, c+s],
        [r+s, c+s],
    ]
    return all(data[r][c] == '#' for r, c in corners)


def checkRot(r, c, ro, co, data, rows, cols):
    corners = [
        [r, c],
        [r+ro, c+co],
        [r+co, c-ro],
        [r+co+ro, c-ro+co],
    ]
    if not all(0 <= r < rows and 0 <= c < cols for r, c in corners):
        return False
    return all(data[r][c] == '#' for r, c in corners)


def main():
    with open('./input2.txt', mode='r') as rf:
        data = list(map(lambda l: list(l.strip()), rf.readlines()))
    rows, cols = len(data), len(data[0])
    res = 0
    for r in range(rows-1):
        for c in range(cols-1):
            size = min(rows-r, cols-c)
            for s in range(1, size):
                sq = checkSquare(r, c, s, data)
                if sq:
                    res += 1
            for ro in range(1, rows-r):
                for co in range(1, cols-c):
                    corners = [
                        [r, c],
                        [r+ro, c+co],
                        [r+co, c-ro],
                        [r+co+ro, c-ro+co],
                    ]
                    if not all(0 <= r < rows and 0 <= c < cols for r, c in corners):
                        continue
                    if all(data[r][c] == '#' for r, c in corners):
                        res += 1
    print(res)


if __name__ == '__main__':
    main()
