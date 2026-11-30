N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

cnt = 0

B.sort()

for i in range(N-M+1) :
    arr = []
    for j in range(i, i+M) :
        arr.append(A[j])
    arr.sort()
    if arr == B :
        cnt += 1

print(cnt)
        