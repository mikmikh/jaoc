def findIdx2variants(data):
    pass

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


def find_possibles(data):
    rows, cols = len(data), len(data[0])
    res = [[None for c in range(cols)] for r in range(rows)]
    for r in range(rows):
        for c in range(cols):
            tile = data[r][c]
            if tile != '.':
                continue
            possibles = find_possibles_at(data, r, c)
            res[r][c] = possibles
    return res


def step(data):
    rows, cols = len(data), len(data[0])
    changed = False
    for r in range(rows):
        for c in range(cols):
            tile = data[r][c]
            if tile != '.':
                continue
            possibles = find_possibles_at(data, r, c)
            if len(possibles) == 1:
                data[r][c] = list(possibles)[0]
                changed = True
    return changed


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


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: list(x.strip()), rf.readlines()))
    print(data)
    print('tile2side2possible', tile2side2possible)
    # find variants for each cell
    # if variants count eq 1 place and check nearby
    rows, cols = len(data), len(data[0])
    pdata = [[None for c in range(cols)] for r in range(rows)]
    possibles = find_possibles(data)
    print(possibles)
    changed = True
    while changed:
        changed = step(data)
    print(data)
    cost = calc_cost(data)
    print(cost)


if __name__ == '__main__':
    main()
