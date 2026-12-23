def gauss(A, b):
    rows, cols = len(A), len(A[0])
    # wal every column
    pivots = set()
    prs= set()
    for pc in range(cols):
        # find pivot cell
        pr = next(r for r in range(rows) if abs(A[r][pc]) > 1e-9 and r not in prs)
        print('pivot', [pr,pc], A[pr][pc])
        pv = A[pr][pc]
        # normalize pivot row
        for c in range(cols):
            A[pr][c] /= pv
        b[pr] /= pv
        # eliminate other rows
        for r in range(rows):
            if r == pr or abs(A[r][pc]) < 1e-9:
                continue
            coef = A[r][pc]
            for c in range(cols):
                A[r][c] -= coef * A[pr][c]
            b[r] -= coef * b[pr]
        print('elim', A, b)
        prs.add(pr)

    res = {}
    for pc in range(rows):
        pr = next(r for r in range(rows) if abs(A[r][pc]) > 1e-9)
        res[pr] = b[pr]
    return res

# 1  1 10
# 1 -1  4

# 1  1 10
# 0 -2 -6

# 1  1 10
# 0  1  3

# 1  0  7
# 0  1  3
def main():
    A = [
        [1, 1],
        [1, -1],
    ]
    b = [10, 4]
    res = gauss(A,b)
    print(res)

if __name__ == "__main__":
    main()
