a = [1,[2,[3,4]],5]

b = []

def f(a):
    for x in a:
        if isinstance(x,list):
            b.extend(f(x))
        else:
            b.append(x)

    return b


print(f(a))



