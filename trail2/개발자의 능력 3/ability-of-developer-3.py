abilities = list(map(int, input().split()))

def get_diff(a, b, c) :
    sum1 = abilities[a] + abilities[b] + abilities[c]
    sum2 = sum(abilities) - sum1
    return abs(sum1-sum2)

min_diff = 3000000

for i in range(6) :
    for j in range(i+1, 6) :
        for k in range(j+1, 6) :
            min_diff = min(min_diff, get_diff(i,j,k))

print(min_diff)
