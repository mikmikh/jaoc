import os

def main():
    # with open('./test.txt', mode='r') as rf:
    with open('./input.txt', mode='r') as rf:
        data = list(map(lambda l: int(l.strip()), rf.readlines()))
    # print(data)
    key2count = {}
    for key in data:
        if key not in key2count:
            key2count[key] = 0
        key2count[key] += 1
    keyValues = list(key2count.items())
    sortedItems = sorted(keyValues, key=lambda x:x[1], reverse=False)
    res = 1
    for i in range(3):
        res *= sortedItems[i][0]
    # print(s)
    print(res)

if __name__ == '__main__':
    main()