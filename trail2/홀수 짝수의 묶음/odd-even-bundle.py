N = int(input())
numbers = list(map(int, input().split()))

cnt = 0

odd, even = [], []

for number in numbers :
    if number % 2 == 1 :
        odd.append(number)

    else :
        even.append(number)

if len(odd) == 0 :
    cnt = 1

else :
    num1, num2 = len(odd), len(even)

    if num1 > num2 :
        cnt += num2 * 2
        num = num1 - num2

        while True :
            if num == 0 :
                break

            elif num == 1 :
                if cnt % 2 == 1 :
                    cnt += 1
                    break

                else :
                    cnt -= 1
                    break

            if cnt % 2 == 0 :
                num -= 2
                cnt += 1

            elif cnt % 2 == 1 :
                num -= 1
                cnt += 1

    elif num1 < num2 :
        cnt = num1 * 2 + 1

    else :
        cnt = num1 * 2

print(cnt)