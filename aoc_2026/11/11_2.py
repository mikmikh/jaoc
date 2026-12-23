import re

#                              1                2                           3      4
REGEX = re.compile(
    r"(?:(?:acc = acc \+ (-?\d+))|(?:acc = (-?\d+) - acc))(?: if acc ([\<\>]) (-?\d+))?")


def apply_cond(intervals, cs, cv, res):
    modifs = {
        '<': [
            # <: (lhs, min(cv-1, lhs))
            lambda i, cv: (
                i[0], min(cv-1, i[1])),
            # >=: (max(cv,lhs), rhs)
            lambda i, cv: (max(cv, i[0]), i[1])
        ],
        '>': [
            # >: (max(cv+1,lhs), rhs)
            lambda i, cv: (max(cv+1, i[0]), i[1]),
            # <=: (lhs, min(cv, rhs))
            lambda i, cv: (i[0], min(cv, i[1])),
        ]
    }
    res = list(filter(lambda x: x[0] <= x[1],
                      (modifs[cs][0 if res else 1](i, cv) for i in intervals)
                      )
                )
    return res


def apply_cmd(intervals, add_val, sub_val):
    # acc = acc + add_val -> (lhs-add_val, rhs-add_val)
    # acc = sub_val - acc -> (sub_val - rhs, sub_val - lhs)
    res = [(i[0]-add_val, i[1]-add_val)
           if add_val is not None
           else (sub_val - i[1], sub_val-i[0])
           for i in intervals]
    return res


# def prune_intervals(intervals):
#     # print('prune_intervals', intervals)
#     return list(filter(lambda x: x[0] <= x[1], intervals))


def merge_intervals(intervals):
    # print('merge_intervals', intervals)
    def find_overlaps(ints):
        n = len(ints)
        res = []
        for i in range(n):
            lhs = ints[i]
            for j in range(i+1, n):
                rhs = ints[j]
                if lhs[0] > rhs[1]+1 or lhs[1] < rhs[0]-1 or rhs[0] > lhs[1]+1 or rhs[1] < lhs[0]-1:
                    continue

                # if not (lhs[0] > rhs[1] or lhs[1] < rhs[0] or rhs[0] > lhs[1] or rhs[1] < lhs[0]):
                res.append(
                    (i, j, (min(lhs[0], rhs[0]), max(lhs[1], rhs[1]))))
                return res
        return res

    def find_overlaps2(ints):
            n = len(ints)
            res = []
            for i in range(n-1):
                j = i+1
                lhs = ints[i]
                rhs = ints[j]
                if lhs[0] > rhs[1]+1 or lhs[1] < rhs[0]-1 or rhs[0] > lhs[1]+1 or rhs[1] < lhs[0]-1:
                    continue
                res.append(
                    (i, j, (min(lhs[0], rhs[0]), max(lhs[1], rhs[1]))))
                return res
            return res
    while True:
        ijres = find_overlaps2(intervals)
        if not len(ijres):
            return intervals
        (i, j, res) = ijres[0]
        intervals = intervals[0:i]+intervals[i+1:j] + intervals[j+1:]+[res]
    


def main():
    with open('./input.txt', mode='r') as rf:
        lines = list(map(lambda x: x.strip(), rf.readlines()))
    # print(lines)
    intervals = [(2026,2026)]
    lines.reverse()
    for li,line in enumerate(lines):
        match = REGEX.search(line)
        groups = match.groups()
        # print(groups)
        # 0     1   2    3
        # acc+ -acc cond check
        av = int(groups[0]) if groups[0] is not None else None
        sv = int(groups[1]) if groups[1] is not None else None
        cs = groups[2]
        cv = int(groups[3]) if groups[3] is not None else None

        intervals_false = []
        intervals_true = intervals
        if cs is not None:
            # have condition, can split
            # cond=false -> interval as is but apply check=false
            # cond=true -> create intervals but apply check=true
            intervals_false = apply_cond(intervals, cs,cv,False)
            # intervals_false = prune_intervals(intervals_false)
            intervals_false = merge_intervals(intervals_false)
            # intervals_true = apply_cond(intervals, cs,cv,True)
            # intervals_true = prune_intervals(intervals_true)
            # intervals_true = merge_intervals(intervals_true)
        intervals_true = apply_cmd(intervals_true, av, sv)

        if cs is not None:
            intervals_true = apply_cond(intervals_true, cs,cv,True)
            # intervals_true = prune_intervals(intervals_true)
            intervals_true = merge_intervals(intervals_true)

        intervals = intervals_false + intervals_true
        # intervals = prune_intervals(intervals)
        intervals = merge_intervals(intervals)
        print(li, len(intervals))
        if li == 55:
            print(intervals)
        # print(intervals)
    print(intervals)
    res = sum(rhs-lhs+1 for lhs,rhs in intervals)
    print(res)
    


if __name__ == '__main__':
    main()
