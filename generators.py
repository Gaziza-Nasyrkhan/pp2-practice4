#1
def squares_generator(N):
    for i in range(N + 1):
        yield i ** 2

print("Squares up to 5:")
for x in squares_generator(5):
    print(x, end=' ')
print("\n" + "-"*30)

#2
n = int(input("Enter n for even numbers: "))
def even_numbers(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i

print("Even numbers:")
print(", ".join(str(x) for x in even_numbers(n)))
print("-"*30)

#3
def divisible_by_3_and_4(n):
    for i in range(n + 1):
        if i % 3 == 0 and i % 4 == 0:
            yield i

print("Divisible by 3 and 4 up to 50:")
for x in divisible_by_3_and_4(50):
    print(x, end=' ')
print("\n" + "-"*30)

#4
def squares(a, b):
    for i in range(a, b + 1):
        yield i ** 2

print("Squares from 3 to 7:")
for x in squares(3, 7):
    print(x, end=' ')
print("\n" + "-"*30)

#5
def countdown(n):
    for i in range(n, -1, -1):
        yield i

print("Countdown from 10:")
for x in countdown(10):
    print(x, end=' ')
print()