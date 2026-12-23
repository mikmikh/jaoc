from collections import deque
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
                heapq.heappush((dists[v], v))
    return dists, prev


WALKABLE = set('.')
OFFSETS = [
    [-1, 0],
    [0, 1],
    [1, 0],
    [0, -1],
]


def field2str(data):
    return '\n'.join(''.join(row) for row in data)


def add_edge(u, v, graph):
    if u not in graph:
        graph[u] = set()
    graph[u].add(v)


def field2graph(data):
    rows, cols = len(data), len(data[0])
    graph = {}
    for r in range(rows):
        for c in range(cols):
            idx = r*cols + c
            tile = data[r][c]
            if tile not in WALKABLE:
                continue
            if idx not in graph:
                graph[idx] = set()
            for ro, co in OFFSETS:
                nr, nc = r+ro, c+co
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                ntile = data[nr][nc]
                if ntile not in WALKABLE:
                    continue
                nidx = nr*cols + nc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                add_edge(idx, nidx, graph)
                add_edge(nidx, idx, graph)
    return graph


def bfs(graph, start):
    queue = deque([start])
    dists = {start: 0}
    while len(queue):
        u = queue.popleft()
        d = dists[u]
        for v in graph[u]:
            if v not in dists or dists[v] > d+1:
                dists[v] = d+1
                queue.append(v)
    return dists


def expand(name, name2rooms):
    recursive = name2rooms[name][0]

    rows, cols = len(recursive), len(recursive[0])
    res = [[None for c in range(cols*cols)] for r in range(rows*rows)]
    for r in range(rows):
        for c in range(cols):
            rname = recursive[r][c]
            mundane = name2rooms[rname][1]
            for mr in range(rows):
                for mc in range(cols):
                    res[r*rows+mr][c*cols+mc] = mundane[mr][mc]
    return res


def main():
    with open('./test.txt', mode='r') as rf:
        lines = list(map(lambda x: x.strip(), rf.readlines()))
    print(lines)
    name = None
    tiles = []
    name2rooms = {}
    for line in lines:
        if line.startswith('Room "'):
            name = line.split('"')[1]
            name2rooms[name] = []
            continue
        if not len(line):
            if len(tiles):
                name2rooms[name].append(tiles)
            tiles = []
            continue
        tiles.append(list(line))
    if len(tiles):
        name2rooms[name].append(tiles)
        tiles = []
    print(name2rooms)
    for name, rooms in name2rooms.items():
        data = rooms[1]
        print(field2str(data))
        graph = field2graph(data)
        rows, cols = len(data), len(data[0])
        door_poss = [
            (0, cols // 2), (rows//2, cols-1),
            (rows-1, cols//2), (rows//2, 0)
        ]
        door_idxs = [r*cols+c for r, c in door_poss]
        n = len(door_idxs)
        s2e2d = {}
        for i in range(n):
            e2d = {}
            dists = bfs(graph, door_idxs[i])
            for j in range(n):
                d = dists[door_idxs[j]] if door_idxs[j] in dists else None
                e2d[j] = d
            s2e2d[i] = e2d
        print(s2e2d)

    exp = expand('T', name2rooms)
    print(field2str(exp))

    # -> t9 ->


if __name__ == '__main__':
    main()
