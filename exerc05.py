def ex5a(x):
    if x == 0:
        return ""
    else:
        return ex5a(x // 2) + str(x % 2)

print(ex5a(10)) 

