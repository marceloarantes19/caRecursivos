def ex4a(x):
    ex4b(x,0,len(x))

def ex4b(x,i,f):
    if (f - i) > 1:
        m = (i + f) // 2
        ex4b(x,i,m)
        ex4b(x,m,f)
        ex4c(x,i,m,f)

def ex4c(x,i,m,f):
    a = x[i:m]
    b = x[m:f]
    ia, ib = 0, 0
    for k in range(i,f):
        if ia < len(a) and (ib >= len(b) or a[ia] <= b[ib]):
            x[k] = a[ia]
            ia += 1
        else:
            x[k] = b[ib]
            ib += 1
x = [5, 4, 3, 2, 1]
ex4a(x)
print(x)
