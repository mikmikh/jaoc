
def step(seed, idx):
    start = idx-1
    count = idx
    for i in range(start+count-1, start-1, -1):
        val = seed[i]
        seed.append(val)


def main():
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda x: x.strip(), rf.readlines()))
    print(data)
    parts = [row.split(': ')[-1] for row in data]
    seed, start, size = list(parts[0]), int(parts[1]), int(parts[2])
    print(seed, start, size)
    idx = 1
    while len(seed) < start+size:
        step(seed, idx)
        idx += 1
    res = seed[start-1:start+size-1]
    print(''.join(res))


if __name__ == '__main__':
    main()
