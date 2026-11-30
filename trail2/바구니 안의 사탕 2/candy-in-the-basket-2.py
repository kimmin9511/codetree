N, K = map(int, input().split())
candy = []
pos = []

for _ in range(N):
    c, p = map(int, input().split())
    candy.append(c)
    pos.append(p)

r = 400

arr = [0] * (r+1)

for num in range(N) :
    arr[pos[num]] += candy[num]

max_val = 0

for i in range(K, r-K+1) :
    sum = 0
    for j in range(i-K, i+K+1) :
        sum += arr[j]

    max_val = max(max_val, sum)

print(max_val)

