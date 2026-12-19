from collections import deque

class Queue :
    def __init__(self) :
        self.dq = deque()

    def push(self, item) :
        self.dq.append(item)

    def empty(self) :
        return not self.dq

    def size(self) :
        return len(self.dq)

    def pop(self) :
        if self.empty() :
            raise Exception("안돼")

        return self.dq.popleft()

    def front(self) :
        if self.empty() :
            raise Exception("안돼")

        return self.dq[0]


N = int(input())
command = []
A = []

q = Queue()

for _ in range(N):
    line = input().split()
    command.append(line[0])
    if line[0] == "push":
        A.append(int(line[1]))
    else:
        A.append(0)

for i in range(N) :
    if command[i] == 'push' :
        q.push(A[i])

    elif command[i] == 'pop' :
        print(q.pop())

    elif command[i] == 'empty' :
        if q.empty() :
            print(1)

        else :
            print(0)

    elif command[i] == 'size' :
        print(q.size())

    elif command[i] == 'front' :
        print(q.front())