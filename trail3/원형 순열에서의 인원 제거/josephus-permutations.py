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


n, k = map(int, input().split())

q = Queue()

arr = [x for x in range(1, n+1)]

for i in range(n) :
    q.push(arr[i])

while q.size() != 0 :
    for j in range(k-1) :
        q.push(q.front())
        q.pop()

    print(q.pop(), end=" ")