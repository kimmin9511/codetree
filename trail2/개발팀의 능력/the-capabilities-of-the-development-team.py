import sys
arr = list(map(int, input().split()))

INT_MAX = sys.maxsize
min_diff = INT_MAX

def torf(a,b,c) :
    return a != b and b != c and c != a


def get_diff(a,b,c,d) :
    sum1 = arr[a] + arr[b]
    sum2 = arr[c] + arr[d]
    sum3 = sum(arr) - sum1 - sum2

    solve = torf(sum1, sum2, sum3) 

    if solve :
        max_sum = max(sum1, sum2, sum3)
        min_sum = min(sum1, sum2, sum3)

        return max_sum - min_sum
    
    else :
        return 5000


for i in range(5) :
    for j in range(i+1, 5) :
        for k in range(5) :
            for l in range(k+1, 5) :
                if i != k and j != l and i != l and j != k :
                    min_diff = min(min_diff, get_diff(i,j,k,l))
                    
if min_diff == 5000 :
    min_diff = -1

print(min_diff)