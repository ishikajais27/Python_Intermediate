import time


def timer(f):


    def w():

        a=time.time()


        f()


        b=time.time()


        print("Time:",
              b-a,
              "seconds")


    return w




@timer
def work():


    time.sleep(2)

    print("Heavy work done")




work()  