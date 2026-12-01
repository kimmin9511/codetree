import sys
ability = list(map(int, input().split()))

def get_diff(a,b,c,d) :
    sum1 = ability[a] + ability[b]
    sum2 = ability[c] + ability[d]
    sum3 = sum(ability) - sum1 - sum2

    max_sum = max(sum1, sum2, sum3)
    min_sum = min(sum1, sum2, sum3)

    return max_sum - min_sum

INT_MAX = sys.maxsize
min_diff = INT_MAX

for i in range(6) :
    for j in range(i+1, 6) :
        for k in range(6) :
            for l in range(k+1, 6) :
                if i != k and j != l and j != k and i != l:
                    min_diff = min(min_diff, get_diff(i,j,k,l))
        
print(min_diff)