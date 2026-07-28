a=list(map(int,input().split()))


b=list(
map(lambda x:x*x,
filter(lambda x:x%2==0,a))
)


print(b)            