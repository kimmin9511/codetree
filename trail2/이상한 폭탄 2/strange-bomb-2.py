N, K = map(int, input().split())
num = [int(input()) for _ in range(N)]

ans = -1

for i in range(N) :
    for j in range(i+1, N) :
        
        if num[i] == num[j] :
            if j-i <= K :
                ans = max(ans, num[j])

print(ans)
