from collections import deque
from copy import deepcopy

WALKABLE = set('.@S')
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
    stations = []
    robots = []
    for r in range(rows):
        for c in range(cols):
            idx = r*cols + c
            tile = data[r][c]
            if tile == 'S':
                stations.append(idx)
            if tile == '@':
                robots.append(idx)
            if tile not in WALKABLE:
                continue
            for ro, co in OFFSETS:
                nr, nc = r+ro, c+co
                ntile = data[nr][nc]
                if ntile not in WALKABLE:
                    continue
                nidx = nr*cols + nc
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue
                add_edge(idx, nidx, graph)
                add_edge(nidx, idx, graph)
    return graph, stations, robots


def bfs(graph, start):
    queue =  deque([start])
    dists = {start: 0}
    while len(queue):
        u = queue.popleft()
        d = dists[u]
        for v in graph[u]:
            if v not in dists or dists[v] > d+1:
                dists[v] = d+1
                queue.append(v)
    return dists


def handle_config(graph, stations, robots):
    r2s2d = {}
    for robot in robots:
        dists = bfs(graph, robot)
        s2d = {}
        for station in stations:
            if station not in dists:
                continue
            s2d[station] = dists[station]
        r2s2d[robot] = s2d
    print('r2s2d', r2s2d)
    res = 0
    for r, s2d in r2s2d.items():
        for s, d in s2d.items():
            res += d
    return res

    # select robot station
    # for robot in robots:
    #     for station, dist in r2s2d[robot].items():

# def find_assignments(ri, rs, r2s2d):
#     res = 0
#     def pick(r,s,r2s2d):
#         # remove from other robots station s
#         for r, s2d in r2s2d.items():

#     for r, s2d in r2s2d.items():
#         for s, d in s2d.items():
#             # pick
#             # not pick
#             find_assignments()


def main():
    with open('./input.txt', mode='r') as rf:
        parts = list(map(lambda x: x.strip(), rf.read().split('\n\n')))
    print(parts)
    fields = [list(map(lambda x: list(x.strip()), filter(
        bool, part.split('\n')))) for part in parts]
    print(fields)
    res = 1
    for field in fields:
        graph, stations, robots = field2graph(field)
        cost = handle_config(graph, stations, robots)
        res *= cost
    print(res)



if __name__ == '__main__':
    main()
