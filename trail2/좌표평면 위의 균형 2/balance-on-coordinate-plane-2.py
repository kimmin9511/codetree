import sys

n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]

INT_MAX = sys.maxsize
ans = INT_MAX

for i in range(0, 101, 2) :
    for j in range(0, 101, 2) :
        cnt1, cnt2, cnt3, cnt4 = 0, 0, 0, 0
        
        for x, y in points :
            if x > i and y > j :
                cnt1 += 1

            elif x > i and y < j :
                cnt2 += 1

            elif x < i and y < j :
                cnt3 += 1

            elif x < i and y > j :
                cnt4 += 1

        max_cnt = max(cnt1, cnt2, cnt3, cnt4)

        ans = min(ans, max_cnt)

print(ans)
