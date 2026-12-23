import heapq


def dijkstra(start, graph):
    dists = {v: 1e9 for v in graph.keys()}
    dists[start] = 0
    prev = {}

    queue = [(dists[v], v) for v in graph.keys()]
    heapq.heapify(queue)

    while len(queue):
        d, u = heapq.heappop(queue)
        if d != dists[u]:
            continue
        for v, w in graph[u]:
            alt = u + w
            if alt < dists[v]:
                dists[v] = alt
                heapq.heappush((dists[v],v))
    return dists,prev


def main():
    arr = []
    start = 0
    graph = {
        0: [(1, 10)]
    }


if __name__ == "__main__":
    main()
