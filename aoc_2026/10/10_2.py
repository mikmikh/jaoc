from collections import deque
from copy import deepcopy
import heapq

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


def build_r2s(graph, stations, robots):
    r2s = {}
    for ri, robot in enumerate(robots):
        dists = bfs(graph, robot)
        for si, station in enumerate(stations):
            if station not in dists:
                continue
            r2s[ri] = si
            break
    return r2s


def build_s2dists(graph, stations):
    s2dists = {}
    for si, station in enumerate(stations):
        dists = bfs(graph, station)
        s2dists[si] = dists
    return s2dists


def config2str(data, stations, robots):
    d = deepcopy(data)
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            d[r][c] = '.' if data[r][c] in WALKABLE else '#'
    for robot in robots:
        r, c = robot // cols, robot % cols
        d[r][c] = '@'
    for robot in stations:
        r, c = robot // cols, robot % cols
        d[r][c] = 'S'
    return field2str(d)


def dists2str(data, s2dists):
    d = deepcopy(data)
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            idx = r*cols + c
            for s, dists in s2dists.items():
                if idx in dists:
                    d[r][c] = f"{dists[idx]}".rjust(2)
            d[r][c] = d[r][c]*(2 if len(d[r][c]) == 1 else 1)
    return field2str(d)


def find_next_steps(data, robots, r2s, s2dists):
    rows, cols = len(data), len(data[0])
    res = []
    for ro, co in OFFSETS:
        ncurrents = []
        dcurrents = []
        for ri, robot in enumerate(robots):
            r, c = robot // cols, robot % cols
            nr, nc = r+ro, c+co
            nrobot = robot
            if data[nr][nc] in WALKABLE:
                nrobot = nr*cols+nc
            si = r2s[ri]
            dists = s2dists[si]
            dist = dists[nrobot]
            ncurrents.append(nrobot)
            dcurrents.append(dist)
        heur = max(dcurrents) * 1000 + sum(dcurrents)
        # print('offset,dists',(ro,co), dcurrents)
        res.append((heur, ncurrents))
    res = sorted(res, key=lambda x: x[0])
    return res


def handle_config(data, graph, stations, robots):
    r2s = build_r2s(graph, stations, robots)
    s2dists = build_s2dists(graph, stations)
    print(s2dists)
    print(dists2str(data, s2dists))
    # return
    steps = 0
    # state = (robots)
    currents = (robot for robot in robots)
    
    queue = [(0, currents)]
    while len(queue):
        _, currents = heapq.heappop(queue)
        heapq.heappush(queue, (heur, ncurrents))
        # for each move find costs for each robots
        off_states = find_next_steps(data, currents, r2s, s2dists)
        print('off_states', off_states)
        print('before')
        print(config2str(data, stations, currents))
        currents = off_states[0][1]
        print('after')
        print(config2str(data, stations, currents))
        steps += 1
        if all(r2s[ri] == crobot for ri, crobot in enumerate(currents)):
            break
        # break
        print(config2str(data, stations, currents))

    return steps


def main():
    with open('./test.txt', mode='r') as rf:
        parts = list(map(lambda x: x.strip(), rf.read().split('\n\n')))
    print(parts)
    fields = [list(map(lambda x: list(x.strip()), filter(
        bool, part.split('\n')))) for part in parts]
    print(fields)
    res = 1
    for field in fields:
        graph, stations, robots = field2graph(field)
        cost = handle_config(field, graph, stations, robots)
        res *= cost
    print(res)


if __name__ == '__main__':
    main()
