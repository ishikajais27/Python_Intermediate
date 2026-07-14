from datetime import datetime

a=datetime.now()


b=datetime(a.year+1,1,1)


c=b-a


h=c.seconds//3600

m=(c.seconds%3600)//60


print(c.days,"Days",h,"Hours",m,"Minutes")