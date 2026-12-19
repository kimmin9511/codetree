class Stack :
    def __init__(self) :
        self.items = []

    def push(self, data) :
        self.items.append(data)

    def empty(self) :
        if len(self.items) == 0 :
            return 0

        return 1

    def pop(self) :
        if self.empty() == 1 :
            return self.items.pop()

    def size(self) :
        return len(self.items)


str = input()
s = Stack()

for i in range(len(str)) :
    if str[i] == '(' :
        s.push('(')

    elif str[i] == ')' :
        s.pop()


if s.size() == 0 :
    if str[0] == ')' :
        print("No")
    
    else :
        print("Yes")

else :
    print("No")