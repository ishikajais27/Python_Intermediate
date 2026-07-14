from itertools import combinations

a=list(map(int,input("Enter elements: ").split()))

b=[]


for i in range(len(a)+1):

    b += list(combinations(a,i))


print(b)