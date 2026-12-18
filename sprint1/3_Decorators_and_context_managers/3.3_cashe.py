from functools import wraps, cache

def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(*args, **kwargs):
        if args in cache:
             return cache[args]
        
        result = func(*args, **kwargs)
        cache[args] = result
        return result
    return wrapper

@memoize
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(300))


@cache
def fib2(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib2(300))