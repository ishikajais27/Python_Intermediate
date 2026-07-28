a=input("Enter list: ").split()

n=int(input("Enter rotation value: "))

d=input("Direction(left/right): ")


if d=="left":

    b=a[n:]+a[:n]

else:   

    b=a[-n:]+a[:-n]


print(b)