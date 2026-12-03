a = int(input("Enter start of range: "))
b = int(input("Enter end of range: "))
for n in range(a, b + 1):
    if n < 2:
        continue
    flag = True
    for i in range(2, n):
        if n % i == 0:
            flag = False
            break
    if flag:
        print(n)

