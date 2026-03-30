def ex7a(n):
    if n == 1:
        return 0
    else:
        return ex7a(n // 2) + 1

n = int(input("Digite um valor inteiro: "))
s = 0
for i in range(n):
    m = n
    s = s + ex7a(m)

print(s)
    