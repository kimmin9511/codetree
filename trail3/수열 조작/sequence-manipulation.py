from collections import deque

n = int(input())

dq = deque()

arr = [x for x in range(1, n+1)]

for num in arr :
    dq.append(num)

while len(dq) != 1 :
    dq.popleft()
    dq.append(dq[0])
    dq.popleft()

print(dq[0])