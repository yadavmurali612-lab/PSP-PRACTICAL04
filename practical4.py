# 1.RIGHT ANGLED STAR PATTERN
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# 2.INVERTED RIGHT ANGLED STAR PATTERN
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# 3.PYRAMID STAR PATTERN
for i in range(1, 6):
    for j in range(5 - i):
        print(" ", end="")
    for k in range(i):
        print("*", end=" ")
    print()


# 4.NUMBER PATTERN
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 5.FLOYD'S TRIANGLE
n = int(input("Enter number of rows: "))
num = 1

for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num = num + 1
    print()