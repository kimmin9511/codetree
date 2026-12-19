class Stack :
    def __init__(self) :
        self.items = []

    def push(self, data) :
        self.items.append(data)

    def pop(self) :
        if not self.empty() :
            return self.items.pop()

    def size(self) :
        return len(self.items)

    def empty(self) :
        return not self.items

    def top(self) :
        return self.items[-1]


N = int(input())
command = []
value = []

for _ in range(N):
    line = input().split()
    command.append(line[0])
    if line[0] == "push":
        value.append(int(line[1]))
    else:
        value.append(0)

s = Stack()

for i in range(N) :
    if command[i] == 'push' :
        s.push(value[i])

    elif command[i] == 'pop' :
        print(s.pop())

    elif command[i] == 'size' :
        print(s.size())

    elif command[i] == 'empty' :
        if s.empty() == True :
            print(1)

        else :
            print(0)

    elif command[i] == 'top' :
        print(s.top())

