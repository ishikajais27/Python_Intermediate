from collections import deque


class Queue:


    def __init__(self):

        self.a=deque()



    def enqueue(self,x):

        self.a.append(x)



    def dequeue(self):

        return self.a.popleft()



q=Queue()


q.enqueue(10)

q.enqueue(20)


print(q.dequeue())

print(q.a)