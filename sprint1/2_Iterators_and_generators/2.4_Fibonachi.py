from itertools import islice, takewhile


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(islice(fib(), 10))) # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

print(sum(filter(lambda x: x % 2 == 0, takewhile(lambda x: x < 4_000_000, fib()))))