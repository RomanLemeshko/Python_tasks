from functools import wraps
from time import perf_counter


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        print(f"Функция {func.__name__} работала {perf_counter() - start} секунд")
        return result
    return wrapper


@timer
def sum(a, b):
    """Эта функция складывает два числа"""
    return a + b

print(sum.__name__) # sum
print(sum.__doc__) # Эта функция складывает два числа
sum(5, 2) # Функция sum работала 5.420297384262085e-07 секунд