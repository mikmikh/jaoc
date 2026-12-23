
def buildGraph():
    s = 'roygbv'
    n = len(s)
    graph = {}
    for ci, cc in enumerate(s):
        if cc not in graph:
            graph[cc] = {}
        for ni in range(n+1):
            nc = s[(ci+ni) % n]
            graph[cc][nc] = ni
    return graph


def main():
    with open('./input2.txt', mode='r') as rf:
        data = rf.read().strip()
    color2count = {}
    for color in data:
        if color not in color2count:
            color2count[color] = 0
        color2count[color] += 1
    graph = buildGraph()
    print(graph)
    s = 0
    prev = 'r'
    while sum(color2count.values()) > 0:
        items = list(graph[prev].items())
        sitems = sorted(items, key=lambda x: x[1], reverse=True)
        next = None
        for item in sitems:
            ic = item[0]
            if ic in color2count and color2count[ic] > 0:
                next = ic
                break
        s += graph[prev][next]
        s += (color2count[next] -1)*6
        color2count[next] = 0
        prev = next
    print(s)


if __name__ == '__main__':
    main()
