a=set(map(int,input("First list: ").split()))

b=set(map(int,input("Second list: ").split()))


if a.issubset(b):

    print("Subset")

elif a.issuperset(b):

    print("Superset")

elif a.isdisjoint(b):

    print("Disjoint")

else:

    print("None")