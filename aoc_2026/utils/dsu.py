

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

def main():
    dsu = DSU(4)
    print(dsu.union(0,1))
    print(dsu.union(2,3))
    print(dsu.union(0,3))
    print(dsu.union(2,1))


if __name__ == '__main__':
    main()