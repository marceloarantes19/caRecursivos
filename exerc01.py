def ex1(x, i, v):
    return - 1 if i == len(x) else i if v == x[i] else ex1(x, i + 1, v) 

print(ex1([1, 2, 3, 4, 5], 0, 7))

