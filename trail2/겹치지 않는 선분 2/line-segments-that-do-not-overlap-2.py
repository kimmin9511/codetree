n = int(input())
lines = [tuple(map(int, input().split())) for _ in range(n)]

def solve(a,b,c,d) :
    torf = False
    if c > d :
        if a > c :
            if b > d :
                torf = True

        else :
            if b < d :
                torf = True

    elif c < d :
        if a < c :
            if b < d :
                torf = True

        else :
            if b > d :
                torf = True

    else :
        if a < c :
            if b < d :
                torf = True

        elif a > c :
            if b > d :
                torf = True


    return torf


result = 0

for i in range(n) :
    cnt = 0

    for j in range(n) :
        if j == i :
            continue
        
        yorn = solve(lines[i][0], lines[i][1], lines[j][0], lines[j][1])

        if yorn :
            cnt += 1

    if cnt == n-1 :
        result += 1

print(result)


        


