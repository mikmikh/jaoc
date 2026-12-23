from copy import deepcopy

# is an obstruction; no traces can pass through this tile.
# . ^>v<  is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | V^ is a vertical trace. It connects to the tiles above and below it.
# - <> is a horizontal trace. It connects to its left and right.
# The last four types of tiles are all corner-shaped traces:
# F v> connects to the tile below it and the tile to the right.
# 7 <v connects to the tile below it and the tile to the left.
# L ^> connects to the tile above it and the tile to the right.
# J <^ connects to the tile above it and the tile to the left.

class DSU:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.ranks = [0 for i in range(n)]
    def find(self, lhs):
        if lhs != self.parent[lhs]:
            self.parent[lhs] = self.find(self.parent[lhs])
        return self.parent[lhs]
    def union(self, lhs,rhs):
        lhs = self.find(lhs)
        rhs = self.find(rhs)
        if lhs == rhs:
            return False
        if self.ranks[lhs] > self.ranks[rhs]:
            self.parent[rhs]=lhs
        elif self.ranks[lhs] < self.ranks[rhs]:
            self.parent[lhs] = rhs
        else:
            self.parent[rhs] = lhs
            self.ranks[lhs]+=1
        return True
        

# ^>v<
TILE_TO_PATTERN = {
    '#': [False, False, False, False],
    '.': [True, True, True, True],
    '|': [True, False, True, False],
    '-': [False, True, False, True],
    'F': [False, True, True, False],
    '7': [False, False, True, True],
    'L': [True, True, False, False],
    'J': [True, False, False, True],
}
OFFSETS = [
    [-1, 0],
    [0, 1],
    [1, 0],
    [0, -1],
]
PLACABLE = set('|-F7LJ')
TILE_TO_COST = {
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}
TILE_SIDE_POSSIBLE = {'.': [PLACABLE, PLACABLE, PLACABLE, PLACABLE]}
for tile in TILE_TO_PATTERN.keys():
    if tile == '.':
        continue
    npattern = TILE_TO_PATTERN[tile]
    side_to_possible = []
    for side_idx, _ in enumerate(OFFSETS):
        opposite_idx = (side_idx + 2) % 4
        possible_for_side = set(ot for ot, op in TILE_TO_PATTERN.items(
        ) if op[opposite_idx] == npattern[side_idx] and ot in PLACABLE)
        side_to_possible.append(possible_for_side)
    TILE_SIDE_POSSIBLE[tile] = side_to_possible

print('TILE_SIDE_POSSIBLE', TILE_SIDE_POSSIBLE)


def find_compatible_tiles(r, c, data):
    rows, cols = len(data), len(data[0])
    res = set(PLACABLE)
    for side_idx, (ro, co) in enumerate(OFFSETS):
        nr, nc = r+ro, c+co
        is_outside = nr < 0 or nr >= rows or nc < 0 or nc >= cols
        ntile = '#' if is_outside else data[nr][nc]
        if ntile == '.':
            continue
        opposite_idx = (side_idx + 2) % 4
        possible = TILE_SIDE_POSSIBLE[ntile][opposite_idx]
        res.intersection_update(possible)
    return res


def calc_cost(data):
    rows, cols = len(data), len(data[0])
    return sum(TILE_TO_COST[data[r][c]] * (1 + r + c * 1000)
               for r in range(rows) for c in range(cols))


def init_possibles(data):
    rows, cols = len(data), len(data[0])
    return [
        [
            find_compatible_tiles(r, c, data) if data[r][c] == '.' else None
            for c in range(cols)]
        for r in range(rows)]


def _propogate_determined(pos, data, pdata):
    rows, cols = len(data), len(data[0])
    queue = [pos]
    while len(queue):
        r, c = queue.pop()
        if not pdata[r][c] or len(pdata[r][c]) > 1:
            continue
        data[r][c] = list(pdata[r][c])[0]
        pdata[r][c] = None
        for ro, co in OFFSETS:
            nr, nc = r+ro, c+co
            is_outside = nr < 0 or nr >= rows or nc < 0 or nc >= cols
            if is_outside:
                continue
            if data[nr][nc] != '.':
                continue
            pdata[nr][nc] = find_compatible_tiles(nr, nc, data)
            # if len(pdata[nr][nc]) == 1:
            queue.append((nr, nc))


def fill_determined(data, pdata):
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            if len(pdata[r][c]) == 1:
                _propogate_determined((r, c), data, pdata)

def _build_dsu(data):
    rows, cols = len(data), len(data[0])
    visited = set()
    dsu = DSU(rows*cols)
    have_loop = False
    for r in range(rows):
        for c in range(cols):
            if (r,c) in visited:
                continue
            visited.add((r,c))
            tile = data[r][c]
            lhs = r*cols+c
            if tile not in PLACABLE:
                continue
            for side_idx, is_conn in enumerate(TILE_TO_PATTERN[tile]):
                if not is_conn:
                    continue
                ro,co = OFFSETS[side_idx]
                nr,nc = r+ro,c+co
                is_outside = nr < 0 or nr >= rows or nc < 0 or nc >= cols
                if is_outside:
                    continue
                if (nr,nc) not in visited:
                    continue
                ntile = data[nr][nc]
                if ntile not in PLACABLE:
                    continue
                visited.add((nr,nc))
                rhs = nr*cols+nc
                added = dsu.union(lhs,rhs)
                have_loop |= not added
                # if not added:
                #     return True, dsu
    return have_loop, dsu

def check_in_data(data, predicate):
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            if predicate(data[r][c]):
                return (r, c)
    return None

def check_dsu(data):
    rows, cols = len(data), len(data[0])
    # print('check_dsu')
    # print_data(data)
    have_loop, dsu = _build_dsu(data)
    # finished, correct
    if not have_loop:
        # print('not have_loop')
        return False, True
    p2is = {}
    for r in range(rows):
        for c in range(cols):
            if data[r][c] not in PLACABLE:
                continue
            idx = r*cols+c
            p = dsu.find(idx)
            if p not in p2is:
                p2is[p] = set()
            p2is[p].add(idx)
    # for lhs, p in enumerate(dsu.parent):
    #     r,c = lhs // cols, lhs % cols
    #     if data[r][c] not in PLACABLE:
    #         continue
    #     if p not in p2is:
    #         p2is[p] = set()
    #     p2is[p].add(lhs)
    if len(p2is) > 1:
        # print(p2is)
        # print('loop and len(p2is) > 1')
        return True, False
    have_dot = check_in_data(data, lambda x: x == '.')
    # print('loop and have_dot', have_dot)
    return True, not have_dot


def data_to_str(data):
    return '\n'.join(''.join(row) for row in data)
def print_data(data):
    print(data_to_str(data))

def find_branches(data, pdata, depth=0):
    rows, cols = len(data), len(data[0])
    fill_determined(data, pdata)
    is_finished, is_correct = check_dsu(data)

    if is_finished:
        return is_finished, is_correct, data
    candidate = None
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            candidate = (r,c)
        if candidate:
            break
    (r,c) = candidate
    for ptile in pdata[r][c]:
        ndata = deepcopy(data)
        npdata = deepcopy(pdata)
        npdata[r][c] = set([ptile])
        # fill_determined(ndata, npdata)
        is_finished, is_correct, cdata = find_branches(ndata, npdata, depth+1)
        # if not is_finished:
        #     print_data(cdata)
        #     raise Exception('not is_finished')
        if not is_finished or not is_correct:
            continue
        return is_finished, is_correct, cdata
    return False, False, data


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: list(x.strip()), rf.readlines()))
    print(data)
    # find variants for each cell
    # if variants count eq 1 place and check nearby
    rows, cols = len(data), len(data[0])
    # pdata = [[None for c in range(cols)] for r in range(rows)]
    pdata = init_possibles(data)
    print('pdata', pdata)
    fill_determined(data, pdata)
    print_data(data)
    # is_correct, loop = check_is_correct(data)
    # print('is_correct,loop', is_correct, loop)
    is_finished, is_correct, cdata = find_branches(data, pdata)
    print('is_finished, is_correct', is_finished, is_correct)
    print_data(cdata)
    cost = calc_cost(cdata)
    print('cost', cost)


if __name__ == '__main__':
    main()
