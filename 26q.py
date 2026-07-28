a=[
("A",25,50000),
("B",30,70000),
("C",22,40000)
]


b=sorted(a,key=lambda x:x[2],reverse=True)


print(b)    