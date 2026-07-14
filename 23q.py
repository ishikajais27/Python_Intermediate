class Stack:


    def __init__(self):

        self.a=[]



    def push(self,x):

        self.a.append(x)



    def pop(self):

        if self.a:

            return self.a.pop()



    def peek(self):

        return self.a[-1]




s=Stack()


s.push(10)
s.push(20)

print(s.peek())

print(s.pop())

print(s.a)