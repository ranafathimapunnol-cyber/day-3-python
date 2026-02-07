# reversed for loop
for i in range(3, 0, -1):

    print(i)

numbers = [1, 2, 3]

for n in reversed(numbers):

    print(n)

# string
for ch in reversed("Python"):

    print(ch)


text = "Python"

for ch in text[::-1]:
    print(ch)

# od or even in for loop
for i in range(300, 320):

    if i % 2 != 0:
        print(i)
    # od or even in while loop
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i)
    i += 1

for i in range(1, 5):
    if i % 2 == 0:
        print(i, "Even")

    else:
        print(i, "Odd")


n = int(input("Enter limit: "))

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, "Even")
    else:
        print(i, "Odd")
