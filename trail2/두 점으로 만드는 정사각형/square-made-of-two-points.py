x1, y1, x2, y2 = map(int, input().split())
a1, b1, a2, b2 = map(int, input().split())

num1 = max(a2, x2) - min(a1, x1)
num2 = max(b2, y2) - min(b1, y1)

if num1 > num2 :
    print(pow(num1, 2))

else :
    print(pow(num2, 2))