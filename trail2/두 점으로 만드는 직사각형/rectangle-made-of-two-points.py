x1, y1, x2, y2 = map(int, input().split())
a1, b1, a2, b2 = map(int, input().split())

num1 = max(a1, a2, x1, x2) - min(a1, a2, x1, x2)
num2 = max(b1, b2, y1, y2) - min(b1, b2, y1, y2)

print(num1 * num2)