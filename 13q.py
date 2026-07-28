a=[
{"name":"A","salary":5000},
{"name":"B","salary":8000}
]


b=sorted(a,key=lambda x:x["salary"],reverse=True)


print(b)    