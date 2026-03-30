def ex8a(n):
    if n == 0:
        return 0
    else:
        return 1 if n == 1 else ex8a(n-1) + ex8a(n-2)

def ex8b(n): # o mesmo do exercício acima so que interativo - Compare-os.
    f1 = 0
    f2 = 1
    for i in range(2, n+1):
        f1, f2 = f2, f1 + f2
    return f2

print(ex8a(10))
print(ex8b(10))
