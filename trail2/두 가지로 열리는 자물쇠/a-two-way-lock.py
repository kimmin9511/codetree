N = int(input())
a1, b1, c1 = map(int, input().split())
a2, b2, c2 = map(int, input().split())

cnt1, cnt2, cnt3 = 0, 0, 0

def dist(x, y):
    d = abs(x - y)
    return min(d, N - d)


def diff(a,b,c,d,e,f) :
    return dist(a,d) <= 2 and dist(b,e) <= 2 and dist(c,f) <= 2 


for i in range(1, N+1) :
    for j in range(1, N+1) :
        for k in range(1, N+1) :
            if diff(i,j,k,a1,b1,c1) :
                cnt1 += 1

            if diff(i,j,k,a2,b2,c2) :
                cnt2 += 1

            if diff(i,j,k,a1,b1,c1) and diff(i,j,k,a2,b2,c2) :
                cnt3 += 1

sum_cnt = cnt1 + cnt2 - cnt3

print(sum_cnt)

            

