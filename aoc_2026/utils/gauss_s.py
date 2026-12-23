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



# i 0123456
# s abacaba
# z 7010301
# b = 4

class ZFunc:
    def __init__(self):
        self.s=[]
        self.z=[]
        self.b = 1 # largest matching suffix

    def add(self, c):
        self.s.append(c)
        self.z.append(0)
        self.z[0]+=1
        # boundary 
        for i in range(self.b, len(self.s)):
            if self.s[i + self.z[i]] == self.s[self.z[i]]:
                self.z[i] += 1
                break
            else:
                self.b = i+1
    def get(self, i):
        idx = i if i < self.b else i % self.b
        return min(self.z[idx], len(self.s)-i)