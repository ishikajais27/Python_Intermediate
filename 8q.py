a=input("Enter words: ").split()

b=[]

for x in a:

    if len(x)>5:

        if x[0].lower() in "aeiou":
            b.append(x)


print(b)