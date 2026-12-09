n = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

cost = 0

for i in range(n-1) :
    sum = 0
    if A[i] - B[i] > 0 :
        sum += A[i] - B[i]
        cost += sum
        A[i+1] += sum

print(cost)