a=input("Names: ").split()

b=list(map(int,input("Scores: ").split()))


c=dict(zip(a,b))


d=sorted(c.items(),key=lambda x:x[1],reverse=True)


for i,x in enumerate(d,1):

    print(i,"Rank:",x[0],x[1])