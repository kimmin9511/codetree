A, B, C = map(int, input().split())

max_num = 0

for i in range(1002) :
    for j in range(1002) :
        if A*i + B*j <= C :
            max_sum1 = A*i + B*j

        if A*j + B*i <= C :
            max_sum2 = A*j + B*i

    max_num = max(max_num, max_sum1, max_sum2)

print(max_num)