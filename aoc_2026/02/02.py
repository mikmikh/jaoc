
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
    with open('./input.txt', mode='r') as rf:
        data = rf.read().strip()
    # print(data)
    graph = buildGraph()
    # print(graph)
    s = 0
    prev = 'r'
    for c in data:
        s += graph[prev][c]
        prev = c
    print(s)


if __name__ == '__main__':
    main()
