def fib(n):

    a=0
    b=1


    for i in range(n):

        yield a

        a,b=b,a+b



n=int(input("Number of terms: "))


for x in fib(n):

    print(x)