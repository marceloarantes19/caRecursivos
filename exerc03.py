def ex3b(x, i, j):
    if j < len(x):
        if x[i] > x[j]:
            x[i], x[j] = x[j], x[i]
        return ex3b(x, i, j + 1)
    else:
        return x

def ex3a(x, i):
    if i < len(x) - 1:
        x = ex3b(x, i, i+1)
        x = ex3a(x, i+1)
    return x

x = [5,4,3,2,1]
print(ex3a(x, 0))



    