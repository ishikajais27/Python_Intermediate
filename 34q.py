a=set(map(int,input("List 1: ").split()))

b=set(map(int,input("List 2: ").split()))


print("Union:",a|b)

print("Intersection:",a&b)

print("Difference:",a-b)

print("Symmetric Difference:",a^b)  