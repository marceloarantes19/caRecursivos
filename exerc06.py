def ex06a(x, a, y):
    if a == len(x):
        print(y)
    else:
        l = y[:]
        r = y[:]
        r.append(x[a])
        ex06a(x, a + 1, l)
        ex06a(x, a + 1, r)

x = [1,2,3,4]
ex06a(x, 0, [])
