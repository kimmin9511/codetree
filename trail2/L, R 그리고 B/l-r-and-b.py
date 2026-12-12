board = [list(input()) for _ in range(10)]

L, B, R = (), (), ()

for i in range(10) :
    for j in range(10) :
        if board[i][j] == 'L' :
            L = (i, j)

        elif board[i][j] == 'B' :
            B = (i, j)

        elif board[i][j] == 'R' :
            R = (i, j)

cnt = 0

if L[0] == R[0] == B[0] :
    if L[1] < R[1] < B[1] or B[1] < R[1] < L[1] :
        cnt = abs(L[1] - B[1]) + 1

    else :
        cnt = abs(L[1] - B[1]) - 1

elif L[1] == R[1] == B[1] :
    if L[0] < R[0] < B[0] or B[0] < R[0] < L[0] :
        cnt = abs(L[0] - B[0]) + 1

    else :
        cnt = abs(L[0] - B[0]) - 1

else :
    cnt = abs(L[0] - B[0]) + abs(L[1] - B[1]) - 1

print(cnt)