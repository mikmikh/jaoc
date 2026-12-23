import math


def executeCommand(num, cmd):
    if cmd == '[bksp]':
        s = str(num)
        if len(s) == 1:
            return 0
        return int(s[:-1])
    if cmd == '[oct]':
        return int(oct(num)[2:])
    if '->' in cmd:
        parts = cmd.split('->')
        lhs = parts[0][1:]
        rhs = parts[1][:-1]
        s = str(num)
        s = s.replace(lhs, rhs)
        return int(s)
    if cmd.startswith('[*'):
        val = int(cmd[2:-1])
        return num * val
    if cmd.startswith('[/'):
        val = int(cmd[2:-1])
        return math.floor(num / val)
    val = cmd[1:-1]
    return int(str(num)+val)


def main():
    with open('./input.txt', mode='r') as rf:
        data = rf.read().strip().split(' ')
    # print(data)
    # print(executeCommand(1, '[bksp]'))
    # print(executeCommand(123, '[oct]'))
    # print(executeCommand(1, '[1]'))
    # print(executeCommand(1, '[*2]'))
    # print(executeCommand(4, '[/2]'))
    # print(executeCommand(4, '[2]'))
    # print(executeCommand(42, '[2->7]'))
    commands = data
    queue = [[0,0]]
    visited = set()
    while len(queue) > 0:
        [val, l] = queue.pop()
        # if val in visited:
        #     continue
        visited.add(val)
        if l >= 3:
            continue
        for cmd in commands:
            nval = executeCommand(val, cmd)
            # if nval in visited:
            #     continue
            queue.append([nval, l+1])
    res = sum(visited)
    print(res)


if __name__ == '__main__':
    main()
