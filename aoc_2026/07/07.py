
def addGraph(u, v, graph):
    if u not in graph:
        graph[u] = set()
    graph[u].add(v)


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    print(data)

    name2node = {}
    for row in data:  # A is at 10606,13707
        if ' is at ' in row:
            # leaf
            [p, cs] = row.split(' is at ')
            pos = list(map(int, cs.split(',')))
            node = (p, [], pos)
            name2node[p] = node
            print('p pos', p, pos)
        elif ' is between ' in row:  # D is between E and B
            # node: 2 deps
            [p, rest] = row.split(' is between ')
            ps = rest.split(' and ')
            node = (p, ps, None)
            name2node[p] = node
        else:  # G is +0,-0 from H
            # node: 1 dep
            [p, rest] = row.split(' is ')
            [off, p1] = rest.split(' from ')
            offset = list(map(int, off.split(',')))
            print('offset', offset, f"[{row}]")
            node = (p, [p1], offset)
            name2node[p] = node

    print('name2node', name2node)

    def topo(root, res):
        rnode = name2node[root]
        for c in rnode[1]:
            topo(c, res)
        res.append(root)
        print('append', root)
        return res

    order = []
    topo('SHOVEL', order)
    print('order', order)
    name2val = {}
    for name in order:
        node = name2node[name]
        val = node[2]
        if len(node[1]) == 1:
            off_from = name2val[node[1][0]]
            offset = node[2]
            val = [off_from[i] + offset[i] for i in range(2)]
        elif len(node[1]) == 2:
            [lhs,rhs] = [name2val[c] for c in node[1]]
            val = [0.5*(lhs[i] + rhs[i]) for i in range(2)]
        name2val[name] = val
    print('name2val', name2val)
    print(name2val['SHOVEL'])
    print(name2val['X'])


if __name__ == '__main__':
    main()
