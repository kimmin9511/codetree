a, b, x, y = map(int, input().split())

ans1 = abs(a-b)

ans2 = abs(a-x) + abs(b-y)

ans3 = abs(a-y) + abs(b-x)

print(min(ans1, ans2, ans3))