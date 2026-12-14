arr = list(map(int, input().split()))

arr.sort()

num1 = arr[0]
num2 = arr[1]
num3 = arr[-1] - num1 - num2

print(num1, num2, num3)