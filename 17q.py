from datetime import date

s=input("Birth date YYYY-MM-DD: ")


y,m,d=map(int,s.split("-"))


a=date.today()


year=a.year-y

month=a.month-m

day=a.day-d


if day<0:

    month-=1
    day+=30


if month<0:

    year-=1
    month+=12



print(year,"Years",month,"Months",day,"Days")