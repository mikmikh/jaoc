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


TILES = '#.|-F7LJ'
PTILES = '|-F7LJ'
SIDES = '^>v<'
side2offset = {
    '^': [-1, 0],
    '>': [0, 1],
    'v': [1, 0],
    '<': [0, -1],
}
offsets = side2offset.values()
side2opp = {
    '^': 'v',
    '>': '<',
    'v': '^',
    '<': '>',
}
tile2conns = {
    '#': '',
    '.': '^>v<',
    '|': '^v',
    '-': '<>',
    'F': 'v>',
    '7': '<v',
    'L': '^>',
    'J': '<^',
}

# find blocks
tile2blocks = {t: [c for c in SIDES if c not in cons]
               for t, cons in tile2conns.items()}
tile2blocks['.'] = list(SIDES)

conn2tiles = {side: [t for t, cons in tile2conns.items() if side in cons]
              for side in SIDES}
block2tiles = {side: [t for t, cons in tile2conns.items() if side not in cons]
               for side in SIDES}

tile2side2possible = {}
for tile in TILES:
    tile2side2possible[tile] = {}
    # for all sides
    for side in SIDES:
        tile2side2possible[tile][side] = set()
        opside = side2opp[side]
        # find possible tiles
        ptiles = set()
        if side in tile2conns[tile]:
            # have connection to this side
            # add all tiles with oppose connection
            ptiles = ptiles.union(conn2tiles[opside])
        if side in tile2blocks[tile]:
            # block
            ptiles = ptiles.union(block2tiles[opside])
        tile2side2possible[tile][side] = set(
            p for p in ptiles if p in ptiles)


def is_inside(r, c, rows, cols):
    return r >= 0 and r < rows and c >= 0 and c < cols


def calc_cost(data):
    tile2cost = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
    }
    rows, cols = len(data), len(data[0])
    res = 0
    for r in range(rows):
        for c in range(cols):
            tile = data[r][c]
            if tile not in tile2cost:
                continue
            cost = tile2cost[tile]
            res += cost * (1 + r + c * 1000)
    return res


def find_possibles_at(data, r, c):
    rows, cols = len(data), len(data[0])
    possibles = set(PTILES)
    for side in SIDES:
        opside = side2opp[side]
        ro, co = side2offset[side]
        nr, nc = r+ro, c+co
        possible_int = None
        if not is_inside(nr, nc, rows, cols):
            possible_int = block2tiles[side]
        else:
            ntile = data[nr][nc]
            possible_int = tile2side2possible[ntile][opside]
        possibles = possibles.intersection(
            possible_int).intersection(PTILES)
    return possibles


def init_possibles(data):
    rows, cols = len(data), len(data[0])
    return [
        [
            find_possibles_at(data, r, c) if data[r][c] == '.' else None
            for c in range(cols)]
        for r in range(rows)]


def _propogate_determined(pos, data, pdata):
    rows, cols = len(data), len(data[0])
    queue = [pos]
    while len(queue):
        r, c = queue.pop()
        if not pdata[r][c] or len(pdata[r][c]) != 1:
            continue
        data[r][c] = list(pdata[r][c])[0]
        pdata[r][c] = None
        for ro, co in offsets:
            nr, nc = r+ro, c+co
            if not is_inside(nr, nc, rows, cols):
                continue
            if data[nr][nc] != '.':
                continue
            pdata[nr][nc] = find_possibles_at(data, nr, nc)
            if len(pdata[nr][nc]) == 1:
                queue.append((nr, nc))


def fill_determined(data, pdata):
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            if len(pdata[r][c]) == 1:
                _propogate_determined((r, c), data, pdata)


def check_loops(data):
    # if went to tail recursion -> found loop, else still correct
    # if "." left in data -> fail
    # if no "." and len of loop equal to PTILES in data -> success

    def walk(pos):
        visited = set()
        stack = [pos]
        while len(stack):
            r, c = stack.pop()
            visited.add((r, c))
            tile = data[r][c]
            loop = True
            for side in tile2conns[tile]:
                ro, co = side2offset[side]
                nr, nc = r+ro, c+co
                ntile = data[nr][nc]
                if ntile not in PTILES:
                    loop = False
                    continue
                npos = (nr, nc)
                if npos in visited:
                    continue
                loop = False
                stack.append(npos)
            if loop:
                return True, visited
        return False, visited

    def check_in_data(data, predicate):
        rows, cols = len(data), len(data[0])
        for r in range(rows):
            for c in range(cols):
                if predicate(data[r][c]):
                    return (r,c)
        return None
                
    dot_pos = check_in_data(data, lambda x: x == '.')
    ptile_pos = check_in_data(data, lambda x: x in PTILES)
    print('dot_pos', dot_pos)
    print('ptile_pos', ptile_pos)
    if not ptile_pos:
        return True
    
    loop, visited = walk(ptile_pos)
    print('loop', loop)
    print('visited', visited)
    if loop and dot_pos:
        return False
    return True


def _find_dot(data):
    rows, cols = len(data), len(data[0])
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            return (r, c)
    return None


def find_branches(data, pdata):
    rows, cols = len(data), len(data[0])
    fill_determined(data,pdata)
    is_correct = check_loops(data)
    if not is_correct:
        return is_correct
    pos = _find_dot(data)
    if not pos:
        return True
    for r in range(rows):
        for c in range(cols):
            if data[r][c] != '.':
                continue
            for ptile in pdata[r][c]:
                ndata = deepcopy(data)
                npdata = deepcopy(pdata)
                ndata[r][c] = ptile
                npdata[r][c] = None
                is_correct = find_branches(ndata, npdata)
                if is_correct:
                    return is_correct
    return False


def main():
    with open('./test.txt', mode='r') as rf:
        data = list(map(lambda x: list(x.strip()), rf.readlines()))
    print(data)
    print('tile2side2possible', tile2side2possible)
    # find variants for each cell
    # if variants count eq 1 place and check nearby
    rows, cols = len(data), len(data[0])
    # pdata = [[None for c in range(cols)] for r in range(rows)]
    pdata = init_possibles(data)
    print(pdata)
    fill_determined(data, pdata)
    print(data)
    is_correct = check_loops(data)
    print('is_correct', is_correct)
    # branches = find_branches(data, pdata)
    # print(branches)
    # changed = True
    # while changed:
    #     changed = step(data)
    # print(data)
    # cost = calc_cost(data)
    # print(cost)


if __name__ == '__main__':
    main()
