import math

def find_n(seed, pos):
    n = math.ceil((-1+(1+8*(pos-seed))**0.5)/2)
    print('find_n',seed,pos,n)
    return n


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    print(data)
    parts = [row.split(': ')[-1] for row in data]
    seed, start, size = list(parts[0]), int(parts[1]), int(parts[2])
    print(seed, start, size)
    start += 100000000000000

    seedLen = len(seed)
    res = []
    for i in range(start,start+size):
        pos = i
        while True:
            if pos < seedLen:
                break
            n = find_n(seedLen, pos)
            slen = seedLen + n*(n+1)*0.5
            print('slen', slen)
            rev = slen - pos
            print('rev', rev)
            brev = n+rev
            print('brev', brev)
            pos = round(brev)
            print('pos', pos)
        res.append(seed[pos-1])
    print(''.join(res))

    


if __name__ == '__main__':
    main()
