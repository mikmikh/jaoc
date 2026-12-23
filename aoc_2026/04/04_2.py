def checkPrint(k, seq):
    for i in range(k):
        ni = i
        s = set()
        while ni < len(seq):
            s.add(seq[ni])
            ni += k
            thld = 2 if '?' in s else 1
            if len(s) > thld:
                return False
    return True            


def findPrint(seq):
    for k in range(1, len(seq)+1):
        succ = checkPrint(k, seq)
        if succ:
            return k
    return None

def main():
    with open('./input2.txt', mode='r') as rf:
        data = list(map(lambda l: l.strip(), rf.readlines()))
    res = 0
    data = [''.join(data)]
    for seq in data:
        k = findPrint(seq)
        res += k
        print(seq, '->', k)
    print('res:',res)


if __name__ == '__main__':
    main()
