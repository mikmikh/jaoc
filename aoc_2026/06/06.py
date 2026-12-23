
def addGraph(u,v,graph):
    if u not in graph:
        graph[u] = set()
    graph[u].add(v)

def removeGraph(u,graph):
    for v in graph[u]:
        graph[v].remove(u)
    del graph[u]

def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    graph = {}
    for row in data:
        [u, vs] = row.split('-')
        for v in vs.split(','):
            addGraph(u,v,graph)
            addGraph(v,u,graph)
    n = len(graph.keys())
    off = 0
    while len(graph) > 1:

        contour = [u for u, vs in graph.items() if len(vs) <= 2]
        for u in contour:
            removeGraph(u, graph)
    res = list(graph.keys())[0]
    print(res)


if __name__ == '__main__':
    main()
