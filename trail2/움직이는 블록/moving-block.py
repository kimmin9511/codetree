n = int(input())
blocks = [int(input()) for _ in range(n)]

num = int(sum(blocks) / n)

ans = 0

for block in blocks :
    if block > num :
        ans += block - num

print(ans)