def ex9a(n):
    return 1 if n == 0 else ex9a(n-1) * n

def ex9b(n): # o mesmo algoritmo interativo - Compare-os
    p = 1
    for i in range(1, n+1):
        p = p * i
    return p

print(ex9a(10))
print(ex9b(10))

