import heapq


def astar(start,finish,graph, dfunc, hfunc):
    g_score = {}
    f_score = {}
    backtrack = {}
    def p2i(r,c):
        return r*cols+c
    def i2p(i):
        return i // cols, i % cols
    
