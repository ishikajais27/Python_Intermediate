def logger(s,*a,**b):

    print("Message:",s)

    print("Extra arguments:")

    for x in a:

        print(x)


    print("Metadata:")

    for k,v in b.items():

        print(k,":",v)



logger(
    "User Login",
    "Admin",
    "Success",
    id=101,
    role="Manager"
)