a={
"John":["Book1","Book2"],
"Sam":["Book3"]
}


b={}


for k,v in a.items():

    for x in v:
        b[x]=k


print(b)