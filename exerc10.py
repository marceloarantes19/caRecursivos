def ex10a(x, i, n):
  im = i
  fe = i * 2 + 1
  fd = i * 2 + 2
  if fe < n and x[fe] > x[im]:
    im = fe
  if fd < n and x[fd] > x[im]:
    im = fd
  if im != i:
    x[i], x[im] = x[im], x[i]
    ex10a(x, im, n) 

def ex10b(x):
    n = len(x)
    for i in range(n // 2 - 1, -1, -1):
        ex10a(x, i, n)
    for i in range(n - 1, 0, -1):
        x[0], x[i] = x[i], x[0]
        ex10a(x, 0, i)

x = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
ex10b(x)
print(x)
