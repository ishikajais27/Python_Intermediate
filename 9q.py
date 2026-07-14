a=list(map(int,input("Enter numbers: ").split()))

b=[]

for x in a:

    if x not in b:
        b.append(x)


print(b)