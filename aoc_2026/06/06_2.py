
def addGraph(u, v, graph):
    if u not in graph:
        graph[u] = set()
    graph[u].add(v)


def removeGraph(u, graph):
    # print('removeGraph', u)
    # print('graph before', graph)
    for v in graph[u]:
        graph[v].remove(u)
    del graph[u]
    # print('graph after',graph)


def addV(lhs, rhs):
    return [lhs[i]+rhs[i] for i in range(len(lhs))]


def subV(lhs, rhs):
    return [lhs[i]-rhs[i] for i in range(len(lhs))]


def mulV(lhs, rhs):
    return [lhs[i]*rhs[i] for i in range(len(lhs))]


def divV(lhs, rhs):
    return [lhs[i]/rhs[i] for i in range(len(lhs))]


def eqV(lhs, rhs):
    return all(abs(lhs[i]-rhs[i]) < 1e-9 for i in range(len(lhs)))


def _matApply(mat, func):
    rows, cols = len(mat), len(mat[0])
    return [[func(mat[ri][ci], ri, ci) for ci in range(cols)] for ri in range(rows)]


def matMulS(mat, s):
    return _matApply(mat, lambda x, ri, ci: x*s)


def matMulV(mat, v):
    rows, cols = len(mat), len(mat[0])
    return [sum(v[ci]*mat[ri][ci] for ci in range(cols)) for ri in range(rows)]


def matMulM(lhs, rhs):
    rs, hs, cs = len(lhs), len(lhs[0]), len(rhs[0])
    return [[sum(lhs[ri][hi]*rhs[hi][ci] for hi in range(hs)) for ci in range(cs)] for ri in range(rs)]


def matAdj_(ar, ac, mat):
    return [[v for ci, v in enumerate(row) if ci != ac] for ri, row in enumerate(mat) if ri != ar]


def matAdj(mat):
    rows, cols = len(mat), len(mat[0])
    return [[((-1) ** (ri+ci)) * matDet(matAdj_(ri, ci, mat)) for ci in range(cols)] for ri in range(rows)]


def matT(mat):
    rows, cols = len(mat), len(mat[0])
    return [[mat[ri][ci] for ri in range(rows)] for ci in range(cols)]


def matDet(mat):
    rows, cols = len(mat), len(mat[0])
    if rows != cols:
        return None
    if rows == 1:
        # print('matDet',mat,mat[0][0])
        return mat[0][0]

    res = 0
    for c in range(cols):
        rem = matAdj_(0, c, mat)
        drem = matDet(rem)
        # print('(-1**c), mat[0][c], drem',(-1**c), mat[0][c], drem)
        res += ((-1)**c) * mat[0][c] * drem
    # print('matDet',mat,res)
    return res


def matInv(mat):
    # print('matInv', mat)
    det = matDet(mat)
    adj = matAdj(mat)
    adjT = matT(adj)
    res = matMulS(adjT, 1/det)
    # print('det', det)
    # print('adjT', adjT)
    # print('res', res)
    return res


def main():
    is_test = False
    # is_test = True

    fname = 'test.txt'
    ti = 7
    m1 = [11, 20]
    m2 = [10, 22]
    m3 = [12, 20]

    if not is_test:
        fname = 'input.txt'
        ti = 2026
        m1 = [47, 30]
        m2 = [29, 59]
        m3 = [56, 35]

    with open(fname, mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    graph = {}
    for row in data:
        [u, vs] = row.split('-')
        u = int(u)
        for v in vs.split(','):
            v = int(v)
            addGraph(u, v, graph)
            addGraph(v, u, graph)
    n = len(graph.keys())
    sn = round(n**0.5)

    print(graph)

    start = next(u for u, vs in graph.items() if len(vs) <= 2)
    grid = {(0, 0): start}
    placed = {start}
    curr = list(graph[start])[0]
    c = 1
    while True:
        grid[(0, c)] = curr
        placed.add(curr)
        if len(graph[curr]) == 2:
            break
        adj = [u for u in graph[curr]
               if u not in placed and len(graph[u]) <= 3]
        # if not len(adj):
        #     print('err', u, graph[u])
        curr = adj[0]
        c += 1

    print('grid', grid)
    print('placed', placed)
    w = c+1
    print('w', w)
    for r in range(1, w):
        for c in range(w):
            above = grid[(r-1, c)]
            print('above', above)
            below = [u for u in graph[above] if u not in placed][0]
            grid[(r, c)] = below
            placed.add(below)
    print('grid', grid)

    v2g = {u: c for c, u in grid.items()}
    print('v2g', v2g)

    def flip(x, y): return (y, x)

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (sn - x, y),
        lambda x, y: (x, sn - y),
        lambda x, y: (sn - x, sn - y),

        lambda x, y: flip(x, y),
        lambda x, y: flip(sn - x, y),
        lambda x, y: flip(x, sn - y),
        lambda x, y: flip(sn - x, sn - y),


        # lambda x,y: (x,y),
        # lambda x,y: (y,x),
        # lambda x,y: (-x,y),
        # lambda x,y: (y,-x),
        # lambda x,y: (x,-y),
        # lambda x,y: (-y,x),
        # lambda x,y: (-x,-y),
        # lambda x,y: (-y,-x),
    ]

    for tFunc in transforms:
        tv1 = tFunc(*v2g[1])
        tv2 = tFunc(*v2g[2])
        tv3 = tFunc(*v2g[3])
        dd1 = subV(tv1, m1)
        dd2 = subV(tv2, m2)
        dd3 = subV(tv3, m3)

        if eqV(dd1, dd2) and eqV(dd1, dd3) and eqV(dd2, dd3):
            res = addV(v2g[ti], dd1)
            print(res)
            break

    # print('shift', shift)
    # res = addV(v2g[7], shift)
    # print(res)

    p1 = v2g[1]
    p2 = v2g[2]
    p3 = v2g[3]
    p4 = v2g[ti]
    p12 = subV(p2, p1)
    p13 = subV(p3, p1)
    m12 = subV(m2, m1)
    m13 = subV(m3, m1)
    # [m12, m13] = A[p12, p13]
    # A = [m12, m13] * [p12, p13]**-1
    matP = [
        [p12[0], p13[0]],
        [p12[1], p13[1]],
    ]
    matM = [
        [m12[0], m13[0]],
        [m12[1], m13[1]],
    ]
    matPinv = matInv(matP)
    A = matMulM(matM, matPinv)
    print('A', A)
    Ap1 = matMulV(A, p1)
    print('Ap1', Ap1)
    t = subV(m1, Ap1)
    print('m1', m1)
    print('t', t)

    print('p4', p4)
    res = addV(t, matMulV(A, p4))
    print('res', res)

    print('p1', addV(t, matMulV(A, p1)), m1)
    print('p2', addV(t, matMulV(A, p2)), m2)
    print('p3', addV(t, matMulV(A, p3)), m3)

    # print(matInv([
    #     [4, 3],
    #     [1, 1],
    # ]))


if __name__ == '__main__':
    main()
