import math
import heapq

LARGE_NUM = math.inf


def dijkstra(start, graph):
    dists = {v: LARGE_NUM for v in graph.keys()}
    dists[start] = 0
    prev = {}

    queue = [(dists[v], v) for v in graph.keys()]
    heapq.heapify(queue)

    while len(queue):
        d, u = heapq.heappop(queue)
        if d != dists[u]:
            continue
        for v, w in graph[u].items():
            alt = dists[u] + w
            if alt < dists[v]:
                dists[v] = alt
                prev[v] = u
                heapq.heappush(queue, (dists[v], v))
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


def prev2trace(prev, start, finish):
    # print('prev2trace', prev, start, finish)
    current = prev[finish]
    trace = [finish, current]
    while True:
        if current not in prev or current == start:
            break
        current = prev[current]
        trace.append(current)
    return trace


def plot_prev(data, prev, start, finish):
    rows, cols = len(data), len(data[0])
    trace = prev2trace(prev, start, finish)
    # print('trace', trace)
    for i, pos in enumerate(trace):
        r, c = pos
        if i == 0:
            c -= 1
        if r < 0 or r >= rows or c < 0 or c >= cols:
            continue
        data[r][c] = 'O'


def add_edge(u, v, w, graph):
    if u not in graph:
        graph[u] = {}
    graph[u][v] = w

# name2portals={'.': {(0,0): [(1,0), 1]}}
# need to find (side_idx, offset) ->

# (si, off) -> {((si,off), len)}


# tiles + portals -> graph (combine adj cell portals)
# convert tile portals to expanded portals
# fill graph
# graph -> portals (dijkstra) on sides

# side==0 -> (r*factor, c*factor + offset)
# side==1 -> (r*factor+offset, (c+1)*factor)
# side==2 -> ((r+1)*factor, c*factor+offset)
# side==2 -> (r*factor+offset, c*factor)
# def portal_to_pos(portal, r, c,  factor):
#     side, offset = portal
#     side_transforms = [
#         lambda r, c, off, factor: (r*factor, c*factor+off),
#         lambda r, c, off, factor: (r*factor+off, (c+1)*factor),
#         lambda r, c, off, factor: ((r+1)*factor, c*factor+off),
#         lambda r, c, off, factor: (r*factor+off, c*factor),
#     ]
#     res = side_transforms[side](r, c, offset, factor)
#     return res


# def pos_to_portal(pos, portal, r, c, rows, cols):
#     if r == 0 and portal[0] == 0:  # ^
#         return (portal[0], pos[1])
#     if r == rows-1 and portal[0] == 2:  # v
#         return (portal[0], pos[1])
#     if c == 0 and portal[0] == 3:  # <
#         return (portal[0], pos[0])
#     if c == cols-1 and portal[0] == 1:  # >
#         return (portal[0], pos[0])
#     return None


# 01234 56789
#   2
def find_available_portals(r, c, data, name2portals):
    rows, cols = len(data), len(data[0])
    name = data[r][c]
    portals = name2portals[name]
    res = []
    for portal in portals.keys():
        ro, co = OFFSETS[portal[0]]
        nr, nc = r+ro, c+co
        if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
            # outside connection
            res.append(portal)
            continue
        nname = data[nr][nc]
        nportals = name2portals[nname]
        cportal = ((portal[0]+2) % 4, portal[1])
        if cportal in nportals:
            # inside connection
            res.append(portal)
            continue
    return res


def field2graph_base(data):
    rows, cols = len(data), len(data[0])
    graph = {}
    pos2portal = {}

    def to_portal(si, r, c, rows, cols):
        if r == 0 and si == 0:  # ^
            return (si, c)
        if r == rows-1 and si == 2:  # v
            return (si, c)
        if c == 0 and si == 3:  # <
            return (si, r)
        if c == cols-1 and si == 1:  # >
            return (si, r)
        return None
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            pos = (r, c)
            for si, (ro, co) in enumerate(OFFSETS):
                nr, nc = r+ro, c+co
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    portal = to_portal(si, r, c, rows, cols)
                    pos2portal[pos] = portal
                    continue
                if data[nr][nc] != '.':
                    continue
                npos = (nr, nc)
                add_edge(pos, npos, 1, graph)
                add_edge(npos, pos, 1, graph)
    return graph, pos2portal


def field2graph(data, name2p2p2w, factor):
    rows, cols = len(data), len(data[0])
    graph = {}
    pos2portal = {}

    def find_pos(portal, r, c):
        si, off = portal
        if si == 0:
            # return ((0,)*factor, off)
            return (r*factor, c*factor+off)
        if si == 1:
            # return (())
            return (r*factor+off, (c+1)*factor)
        if si == 2:
            return ((r+1)*factor, c*factor+off)
        if si == 3:
            return (r*factor+off, c*factor)

    def find_next_portal(portal, r, c):
        si, off = portal
        side = c if si % 2 == 0 else r
        return (si, side*factor + off)
        return (si, *off, side)
    for r in range(rows):
        for c in range(cols):
            name = data[r][c]
            p2p2w = name2p2p2w[name]
            for lp in p2p2w.keys():
                lpos = find_pos(lp, r, c)
                # if lpos[0] > 1e9:
                #     print('lpos', lpos)
                for rp in p2p2w[lp].keys():
                    rpos = find_pos(rp, r, c)
                    ro, co = OFFSETS[rp[0]]
                    nr, nc = r+ro, c+co
                    is_outside = nr < 0 or nr >= rows or nc < 0 or nc >= cols
                    # check connection to side cell (add to pos2portal)
                    if is_outside:
                        nrp = find_next_portal(rp, r, c)
                        pos2portal[rpos] = nrp
                    else:
                        nname = data[nr][nc]
                        np2p2w = name2p2p2w[nname]
                        np = ((rp[0]+2) % 4, rp[1])
                        if np not in np2p2w:
                            # no matching connections between adj cells
                            continue
                    w = p2p2w[lp][rp]
                    # check if same side (add +1 for room transition)
                    if lp[0] != rp[0]:
                        w += 1
                    # build graph on pos
                    add_edge(lpos, rpos, w, graph)
                    add_edge(rpos, lpos, w, graph)

    return graph, pos2portal


# def bfs(graph, start):
#     queue = deque([start])
#     dists = {start: 0}
#     while len(queue):
#         u = queue.popleft()
#         d = dists[u]
#         for v in graph[u]:
#             if v not in dists or dists[v] > d+1:
#                 dists[v] = d+1
#                 queue.append(v)
#     return dists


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


def parse_rooms(lines):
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
    return name2rooms


def main():
    with open('./input.txt', mode='r') as rf:
        lines = list(map(lambda x: x.strip(), rf.readlines()))
    print(lines)
    name2rooms = parse_rooms(lines)

    factor = 1
    room_size = 1
    pos2portal = None

    prevs = {}
    for iter in range(10):
        name2p2p2w_new = {}
        for name, rooms in name2rooms.items():
            data = rooms[1] if iter == 0 else rooms[0]
            room_size = len(data)
            graph, pos2portal = field2graph(
                data, name2p2p2w, factor) if iter > 0 else field2graph_base(data)
            # print('graph', name, graph)
            # print(field2str(data))

            portal_poss = list(pos2portal.keys())
            n = len(portal_poss)
            p2p2w_new = {}
            prevs[name] = {}
            for i in range(n-1):
                pos = portal_poss[i]
                dists, prev = dijkstra(pos, graph)
                prevs[name][pos] = prev
                portal = pos2portal[pos]
                for j in range(i+1, n):
                    npos = portal_poss[j]
                    if npos not in dists or dists[npos] >= LARGE_NUM:
                        continue
                    w = dists[npos]
                    if iter > 0:
                        # trim room outer last pos
                        w -= 1
                    nportal = pos2portal[npos]
                    add_edge(portal, nportal, w, p2p2w_new)
                    add_edge(nportal, portal, w, p2p2w_new)
            name2p2p2w_new[name] = p2p2w_new
            if name == 'T':
                print('FINISHED iter', iter)
            # break
        name2p2p2w = name2p2p2w_new
        factor *= room_size
        # factor = 5 if iter > 0 else 1
        print('name2p2p2w', iter, name2p2p2w)
        # if iter == 1:
        #     break
    # print('name2portals', name2portals)
    # find min w in T: {(3, *): {(1, *): w}}
    ws = []
    w2se = {}
    for sportal, portal2w in name2p2p2w['T'].items():
        if sportal[0] != 3:
            continue

        for eportal, w in portal2w.items():
            if eportal[0] != 1:
                continue
            w2se[w] = [sportal, eportal]
            ws.append(w)
    min_w = min(ws)

    # debug
    # [sportal, eportal] = w2se[min_w]
    # portal2pos = {v: k for k, v in pos2portal.items()}
    # start = portal2pos[sportal]
    # finish = portal2pos[eportal]
    # prev = prevs['T'][start]
    # print(prev)
    # field = expand('T', name2rooms)
    # field = name2rooms['T'][1]
    # plot_prev(field, prev, start, finish)
    # print(field2str(field))

    # result
    print('res', min_w)


if __name__ == '__main__':
    main()
