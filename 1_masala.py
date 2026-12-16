n = int(input("n = "))
total = 0

for i in range(1, n + 1):
    print(i, end=" ")
    total += i

print(f"\nYig'indi: {total}")