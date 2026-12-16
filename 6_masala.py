son = int(input("son = "))

if son == 0:
    print(0)
else:
    num = abs(son)
    while num > 0:
        print(num % 10, end=" ")
        num //= 10
    print()