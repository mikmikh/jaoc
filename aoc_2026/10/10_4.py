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
    
    for robot in stations:
        r, c = robot // cols, robot % cols
        d[r][c] = 'S'
    for robot in robots:
            r, c = robot // cols, robot % cols
            d[r][c] = '@'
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


def state2costs(robots, r2s, s2dists):
    return tuple(s2dists[r2s[ri]][robot] for ri, robot in enumerate(robots))


def state2nexts(data, robots):
    rows, cols = len(data), len(data[0])
    res = []
    for ro, co in OFFSETS:
        offset_robots = []
        for ri, robot in enumerate(robots):
            r, c = robot // cols, robot % cols
            nr, nc = r+ro, c+co
            nrobot = robot
            if data[nr][nc] in WALKABLE:
                nrobot = nr*cols+nc
            offset_robots.append(nrobot)
        res.append(tuple(offset_robots))
    return res


def handle_config(data, graph, stations, robots):
    r2s = build_r2s(graph, stations, robots)
    s2dists = build_s2dists(graph, stations)
    print(s2dists)
    print(dists2str(data, s2dists))
    start_state = tuple(robots)

    def heur(state):
        costs = state2costs(state, r2s, s2dists)
        return max(costs)
        return max(costs) * 141*141 + sum(costs)
    state2d = {start_state: 0}  # dist (step count to this state)
    state2g = {start_state: 0+heur(start_state)}  # heur (dists)
    queue = [(state2g[start_state], start_state)]
    step = 0
    while len(queue):
        step += 1
        # print(queue)
        # print('state2g',state2g)
        queue = sorted(queue, key=lambda x: -x[0])
        prev_g, state = queue.pop()
        
        if step > 100 and step < 123:
            print('state',state)
            print(config2str(data, stations, state))
        d = state2d[state]
        g = d+heur(state)
        if prev_g != g:
            continue
        nstates = state2nexts(data, state)
        for nstate in nstates:
            if nstate not in state2d or d+1 < state2d[nstate]:
                state2d[nstate] = d+1
            nh = heur(nstate)
            ng = state2d[nstate] + nh
            if nstate not in state2g or ng < state2g[nstate]:
                state2g[nstate] = ng
                queue.append((state2g[nstate], nstate))
        if all(stations[r2s[ri]] == crobot for ri, crobot in enumerate(state)):
            return state2d[state]
    return None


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
        cost = handle_config(field, graph, stations, robots)
        print('cost',cost)
        res *= cost
    print(res)


if __name__ == '__main__':
    main()
