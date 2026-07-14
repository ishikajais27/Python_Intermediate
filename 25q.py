a=list(map(int,input("Sorted list: ").split()))

x=int(input("Search value: "))


def search(a,l,r,x):

    if l<=r:

        m=(l+r)//2


        if a[m]==x:

            return m


        elif a[m]>x:

            return search(a,l,m-1,x)


        else:

            return search(a,m+1,r,x)


    return -1



print(search(a,0,len(a)-1,x))