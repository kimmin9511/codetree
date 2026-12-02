N, M, D, S = map(int, input().split())

p, m, t = [], [], []
for _ in range(D):
    person, milk, time = map(int, input().split())
    p.append(person)
    m.append(milk)
    t.append(time)

sick_p, sick_t = [], []
for _ in range(S):
    person, time = map(int, input().split())
    sick_p.append(person)
    sick_t.append(time)

arr = [0] * 51

for i in range(D) :
    for j in range(S) :
        if p[i] == sick_p[j] :
            if t[i] < sick_t[j] :
                arr[m[i]] += 1

_list = []

for num in range(len(arr)) :
    if arr[num] >= S :
        _list.append(num)

cnt = 0

for j in range(len(_list)) :
    eat_person = []

    for i in range(D) :
        if m[i] == _list[j] :
            if p[i] in eat_person :
                continue

            else :
                eat_person.append(p[i])

        cnt = max(cnt, len(eat_person))

print(cnt)

        




