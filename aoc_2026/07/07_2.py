def _gauss_find_pivot(eqs, vistiedEqIdxs):
    for i, eq in enumerate(eqs):
        if i in vistiedEqIdxs:
            continue
        # find non zero coef
        for key,val in eq[0].items():
            if abs(val) < 1e-9:
                continue
            return i,key
    return None, None

def _prune(d):
    return {k:v for k,v in d.items() if abs(v) >= 1e-9}


def _get_solution(eqs):
    # check if no solution
    no_sol = any(not len(eq[0]) and abs(eq[1]) > 1e-9 for eq in eqs)
    if no_sol:
        return None, 'no_sol'
    
    # find values for vars (if inf many, return non zero for first, others zero)
    res = {}
    for eq in eqs:
        key = next((k for k in eq[0].keys()), None)
        if key is None:
            continue
        res[key] = eq[1]/eq[0][key]
        for okey in eq[0].keys():
            if okey == key:
                continue
            res[okey] = 0
                
    inf_many_sol = any(len(eq[0]) > 1 for eq in eqs)
    if inf_many_sol:
        return res, 'inf_many_sol'
    
    return res, 'one_sol'

def gauss(eqs):
    vistiedEqIdxs = set()
    # find pivot row, rememober
    while True:
        eqIdx, pkey = _gauss_find_pivot(eqs, vistiedEqIdxs)
        if eqIdx is None:
            # finished
            break
        vistiedEqIdxs.add(eqIdx)
        # normalize
        peq = eqs[eqIdx]
        coef = peq[0][pkey]
        peq[0] = {k:v/coef for k,v in peq[0].items()}
        peq[1] /= coef
        # eliminate col (may create non zeros)
        for ei, oeq in enumerate(eqs):
            if ei == eqIdx or pkey not in oeq[0] or abs(oeq[0][pkey]) < 1e-9:
                continue
            factor = oeq[0][pkey]
            for pk,pv in peq[0].items():
                if pk not in oeq[0]:
                    oeq[0][pk] = 0
                oeq[0][pk] -= pv * factor
            oeq[1] -= peq[1] * factor
            oeq[0] = _prune(oeq[0])
    res = _get_solution(eqs)
    return res


def parseEqs(data):
    res = []
    for row in data:  # A is at x0,y0
        if ' is at ' in row:
            # Ax=x0
            [lhs, cs] = row.split(' is at ')
            [x, y] = list(map(int, cs.split(',')))
            res.append([{'_'.join([lhs,'x']): 1}, x])
            res.append([{'_'.join([lhs,'y']): 1}, y])
        elif ' is between ' in row:  # C is between A and B
            # 2*C-A-B=0
            [mid, rest] = row.split(' is between ')
            [lhs, rhs] = rest.split(' and ')
            res.append([{'_'.join([mid,'x']): 2, '_'.join([lhs,'x']): -1, '_'.join([rhs,'x']): -1}, 0])
            res.append([{'_'.join([mid,'y']): 2, '_'.join([lhs,'y']): -1, '_'.join([rhs,'y']): -1}, 0])
        else:  # B is +0,-0 from A
            # B-A=x0
            [lhs, rest] = row.split(' is ')
            [deltaS, rhs] = rest.split(' from ')
            [x,y] = list(map(int, deltaS.split(',')))
            res.append([{'_'.join([lhs,'x']): 1, '_'.join([rhs,'x']): -1}, x])
            res.append([{'_'.join([lhs,'y']): 1, '_'.join([rhs,'y']): -1}, y])
    return res


def topo(root, res, name2node):
    rnode = name2node[root]
    for c in rnode[1]:
        topo(c, res, name2node)
    res.append(root)
    return res


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    print(data)

    eqs = parseEqs(data)
    print(eqs)

    (k2v, sol) = gauss(eqs)
    print(k2v, sol)
    print(k2v['X_x'], k2v['X_y'])



if __name__ == '__main__':
    main()
