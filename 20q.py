class PowerOfTwo:

    def __init__(self,n):

        self.n=n
        self.a=0


    def __iter__(self):

        return self


    def __next__(self):

        if self.a<=self.n:

            b=2**self.a

            self.a+=1

            return b

        else:

            raise StopIteration



n=int(input("Maximum exponent: "))


for x in PowerOfTwo(n):

    print(x)    