X, Y = map(int, input().split())

ans = 0

for num in range(X, Y+1) :
    number = num%10 + (num//10)%10 + (num//100)%10 + (num//1000)%10 + num//10000

    ans = max(ans, number)

print(ans)