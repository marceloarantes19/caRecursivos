def ex2(x, li, ls, v):
    if li > ls:
        return -1
    else:
        i = (li + ls) // 2
        if v == x[i]:
            return i
        else:
            return ex2(x, li, i - 1, v) if v < x[i] else ex2(x, i + 1, ls, v)


x = [1, 2, 3, 4, 5, 11, 15, 17, 18, 19, 22, 30]
print(ex2(x, 0, (len(x) - 1),  22))

