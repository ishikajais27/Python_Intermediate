from datetime import datetime, timedelta

s=input("Start date YYYY-MM-DD: ")

n=int(input("Business days: "))


a=datetime.strptime(s,"%Y-%m-%d")


while n>0:

    a=a+timedelta(days=1)

    if a.weekday()<5:
        n-=1


print(a.date())