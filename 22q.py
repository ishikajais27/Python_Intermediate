class Node:

    def __init__(self,d):

        self.d=d
        self.next=None



class LinkedList:


    def __init__(self):

        self.head=None



    def append(self,d):

        n=Node(d)


        if self.head==None:

            self.head=n


        else:

            a=self.head


            while a.next:

                a=a.next


            a.next=n



    def display(self):

        a=self.head


        while a:

            print(a.d,end=" -> ")

            a=a.next



l=LinkedList()


n=int(input("Number of nodes: "))


for i in range(n):

    x=input("Value: ")

    l.append(x)



l.display()