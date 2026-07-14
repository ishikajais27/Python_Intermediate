class Database:


    def __enter__(self):

        print("Connected")

        return self



    def __exit__(self,a,b,c):

        print("Disconnected")




with Database():

    print("Working with database")

    # If error happens,
    # __exit__ still runs