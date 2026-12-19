from collections import deque

n = int(input())
command = []
num = []

for _ in range(n):
    line = input().split()
    command.append(line[0])
    if line[0] in ["push_front", "push_back"]:
        num.append(int(line[1]))
    else:
        num.append(0)

dq = deque()

for i in range(n) :
    if command[i] == 'push_front' :
        dq.appendleft(num[i])

    elif command[i] == 'push_back' :
        dq.append(num[i])

    elif command[i] == 'pop_front' :
        print(dq.popleft())

    elif command[i] == 'pop_back' :
        print(dq.pop())

    elif command[i] == 'size' :
        print(len(dq))

    elif command[i] == 'empty' :
        if not dq :
            print(1)

        else :
            print(0)

    elif command[i] == 'front' :
        print(dq[0])

    elif command[i] == 'back' :
        print(dq[-1])